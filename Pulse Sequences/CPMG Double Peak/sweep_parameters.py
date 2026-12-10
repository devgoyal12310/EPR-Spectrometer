import numpy as np

print("Start")

from CPMGExp import CPMGExp
from CPMGParameters import CPMGParameters
from EPRHardware import EPRHardware
from Sweep import Sweep
import numpy as np

parameters = CPMGParameters()

# Keep hardware declaration and experiment after mw_freq is defined
parameters.pulse_freq = 100*1e6  #Hz #20e6 # Decides what the MW frequency is set to - should be average of pulse_freq_1 and pulse_freq_2
parameters.mw_freq = 9.6847  # GHz
parameters.B0_field = 3380  #Gauss. Set Nothing.

#Magnetic field should be set in Ox_PS_field_setter.py

hardware = EPRHardware(parameters)
experiment = CPMGExp(parameters,hardware)

hardware.set_iq_offset(0.01628,-0.03015)


#print(f"Running experiment {i*16}/1024")


# Pulse sequence
parameters.envelope = "gaussian"
parameters.seq_offset_ns = 5000
parameters.pi_by_two_pulse_ns = 500
parameters.gap_len1_ns = 5500 #The END of the pi/2 to the START of the pi
parameters.pi_pulse_ns = parameters.pi_by_two_pulse_ns
parameters.trigger_offset_ns = 0
parameters.switch_pulse_ns = 18000
parameters.pi_by_two_axis = "+X"
parameters.pi_axis = "+Y" #+X, -X, +Y, -Y


# Acquisition
parameters.shot_repetition_time_ns = 1e6
parameters.shots_number = 2048

# MW amplitudes

#first peak
parameters.pi_by_two_amplitude_1 = 0.0225 #0.016
parameters.pi_amplitude_1 =0.045#0.032


#second peak
parameters.pi_by_two_amplitude_2 = 0.0275
parameters.pi_amplitude_2 = 0.055

# Pulse Frequencies
parameters.pulse_freq_1 = 88.6e6  #Hz
parameters.pulse_freq_2 = 104.5e6  #Hz
#14NC60: 15.85 MHz, 15NC60: 22.3 mHz

parameters.cpmg_pulse_ns = parameters.pi_by_two_pulse_ns #same as pi amplitude
parameters.cpmg_count = 4  # Should be a mulitple of the number of axes put - if two axes are defined, they will be repeated
parameters.cpmg_gap_len_ns = 2*parameters.gap_len1_ns
parameters.cpmg_detection_bool = True  #True = intermediate gates open over multipulse / Flase - closed.
parameters.cpmg_double_peak_gap = 2500 #gap_leng between the START of freq1 peak and the START freq2 peak.

parameters.cpmg_pulse_axes_1 = ["+Y"]
parameters.cpmg_pulse_amplitudes_1 = [0.045]
parameters.cpmg_pulse_phase_offsets_1 = [0]

parameters.cpmg_pulse_axes_2 = ["+Y"]
parameters.cpmg_pulse_amplitudes_2 = [0.055]
parameters.cpmg_pulse_phase_offsets_2 = [0]


# RF Section:
parameters.rf_amp = 0.05
parameters.rf_phase= 0 # \+phi, deg. sin (x+phi)
parameters.rf_freq_fac = 1.0

parameters.rf_frequency =  parameters.rf_freq_fac*(1/(4*parameters.gap_len1_ns+2*parameters.cpmg_pulse_ns)) *1e9


#sweep_value_min = 3500
#sweep_value_max = 11000
#sweep_value_step = 100 #100ns = 5 MHz
sweep_value_min = 0*(1/(4*parameters.gap_len1_ns+2*parameters.cpmg_pulse_ns))*1e9
sweep_value_max = 2.0*(1/(4*parameters.gap_len1_ns+2*parameters.cpmg_pulse_ns))*1e9
sweep_value_step = 0.05*(1/(4*parameters.gap_len1_ns+2*parameters.cpmg_pulse_ns))*1e9

parameters.filename = f"N14C60_mainB_rf_200mV_tau_" + \
                      "{:.2f}".format(parameters.gap_len1_ns*1e-3).replace('.', 'p') + "us_cpmg_" + \
                      "{:.0f}".format(parameters.cpmg_count).replace('.', 'p') + "_" + \
                      "rf_freq_from_" + "{:.2f}".format(sweep_value_min*1e-3).replace('.', 'p') + "_to_" + \
                      "{:.2f}".format(sweep_value_max*1e-3).replace('.', 'p')+ "us"

sweep = Sweep( experiment_class=CPMGExp,
                parameters=parameters,
                hardware=hardware,
                parameter_name="rf_frequency",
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

