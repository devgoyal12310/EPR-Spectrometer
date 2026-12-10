import numpy as np

print("Start")

from CPMGNutationExp import CPMGNutationExp
from CPMGParameters import CPMGParameters
from EPRHardware import EPRHardware
from Sweep import Sweep
import numpy as np

parameters = CPMGParameters()

# Keep hardware declaration and experiment after mw_freq is defined
parameters.pulse_freq = 100*1e6  #Hz #20e6 # Decides what the MW frequency is set to - should be average of pulse_freq_1 and pulse_freq_2
parameters.mw_freq = 9.6847  # GHz
parameters.B0_field = 3380  #Gauss. Set Nothing.


#====================================
Tdelay_ns = 8000 #20000
tau_ns = 6000
gab_between_double_peak_ns = 3000

#For detection Hahn echo
pi_pulse_amp_peak_one = 0.06
pi_pulse_amp_peak_two = 0.06

# 26 nov 2026 Temporal... Let's make it tidy later.
#===================================



#Magnetic field should be set in Ox_PS_field_setter.py

hardware = EPRHardware(parameters)
experiment = CPMGNutationExp(parameters,hardware)

hardware.set_iq_offset(0.01628,-0.03015)
#print(f"Running experiment {i*16}/1024")

# Pulse sequence
parameters.envelope = "gaussian"
parameters.seq_offset_ns = 10000
parameters.pi_by_two_pulse_ns = 500
parameters.gap_len1_ns = Tdelay_ns #T_delay time of three pulse nutation. The END of the pi/2 to the START of the pi.
parameters.pi_pulse_ns = parameters.pi_by_two_pulse_ns
parameters.trigger_offset_ns = -3000 #If you set -gap between double peak, the trigger will be set to be Echo 1
parameters.switch_pulse_ns = 19000
parameters.pi_by_two_axis = "+X"
parameters.pi_axis = "+X" #+X, -X, +Y, -Y


# Acquisition
parameters.shot_repetition_time_ns = 1e6
parameters.shots_number = 1024

# MW amplitudes

#first peak
parameters.pi_by_two_amplitude_1 = 0.0 # sweeping theta pulse
parameters.pi_amplitude_1 = pi_pulse_amp_peak_one*0.5 # The pi/2 pulse of Three pulse nutation


#second peak
parameters.pi_by_two_amplitude_2 = 0.0 # sweeping theta pulse
parameters.pi_amplitude_2 = pi_pulse_amp_peak_two*0.5 # The pi/2 pulse of Three pulse nutation

# Pulse Frequencies
parameters.pulse_freq_1 = 88.7e6  #Hz
parameters.pulse_freq_2 = 104.6e6  #Hz
#14NC60: 15.85 MHz, 15NC60: 22.3 mHz

parameters.cpmg_pulse_ns = parameters.pi_by_two_pulse_ns #same as pi amplitude
parameters.cpmg_count = 1  # Should be a mulitple of the number of axes put - if two axes are defined, they will be repeated
parameters.cpmg_gap_len_ns = tau_ns
parameters.cpmg_detection_bool = True  #True = intermediate gates open over multipulse / Flase - closed.
parameters.cpmg_double_peak_gap = gab_between_double_peak_ns #gap_leng between the START of freq1 peak and the START freq2 peak.

parameters.cpmg_pulse_axes_1 = ["+X"]
parameters.cpmg_pulse_amplitudes_1 = [pi_pulse_amp_peak_one] # pi pulse of Three pulse nutation
parameters.cpmg_pulse_phase_offsets_1 = [0]

parameters.cpmg_pulse_axes_2 = ["+X"]
parameters.cpmg_pulse_amplitudes_2 = [pi_pulse_amp_peak_two] # pi pulse of Three pulse nutation
parameters.cpmg_pulse_phase_offsets_2 = [0]


# RF Section:
parameters.rf_amp = 0.0
parameters.rf_phase= 0 # \+phi, deg. sin (x+phi)
parameters.rf_freq_fac = 1.0

parameters.rf_frequency =  parameters.rf_freq_fac*(1/(4*parameters.gap_len1_ns+2*parameters.cpmg_pulse_ns)) *1e9


sweep_value_min = 0
sweep_value_max = 0.5
sweep_value_step = 0.005 #100ns = 5 MHz

parameters.filename = f"N14C60_mainB_peak_one_pulse_nut_tau_" + \
                      "{:.3f}".format(parameters.gap_len1_ns*1e-3).replace('.', 'p') + "us_cpmg_" + \
                      "{:.0f}".format(parameters.cpmg_count).replace('.', 'p') + "_" + \
                      "peak_two_amp_from_" + "{:.3f}".format(sweep_value_min).replace('.', 'p') + "_to_" + \
                      "{:.3f}".format(sweep_value_max).replace('.', 'p')

#parameters.filename =f"three_ppulse_nutation_double_peak_test_sweep_peak2"

sweep = Sweep( experiment_class=CPMGNutationExp,
                parameters=parameters,
                hardware=hardware,
                parameter_name="pi_by_two_amplitude_1",
                sweep_values=np.concatenate([
                                np.arange(sweep_value_min, sweep_value_max + sweep_value_step, sweep_value_step)
                    ])
            )

try:

    results = sweep.run()

except KeyboardInterrupt:

    print("\nExperiment interrupted by user.")

finally:

    print("Disposing hardware...")
    hardware.dispose()
    print("Hardware disposed.")
