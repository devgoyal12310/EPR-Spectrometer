import time

from InversionRecoveryExp import InversionRecoveryExp
from InversionRecoveryParameters import InversionRecoveryParameters
from EPRHardware import EPRHardware
from Sweep import Sweep
import numpy as np

parameters = InversionRecoveryParameters()



# Initialization of instruments
parameters.mw_freq = 9.6465 #9.68956
parameters.B0_field = 2340 #Setting nothing. Just to record the parameter.
parameters.pulse_freq = 100e6


hardware = EPRHardware(parameters) # Should be kept after frequencies
#hardware.set_iq_offset(0.01628,-0.03015)
experiment = InversionRecoveryExp(parameters,hardware)

# Pulse sequence
parameters.envelope = 'square'
parameters.seq_offset_ns = 1000
parameters.pi_by_two_pulse_ns = 200
parameters.gap_len1_ns = 1200
parameters.pi_pulse_ns = parameters.pi_by_two_pulse_ns
parameters.trigger_offset_ns = 300
parameters.switch_pulse_ns = 1500

# Acquisition
parameters.shot_repetition_time_ns = 20e6
parameters.shots_number = 512

# MW amplitudes
parameters.pi_amplitude = 0.051
parameters.pi_by_two_amplitude = 0.102


#Inversion Pulse Parameters

parameters.inversion_pulse_ns = parameters.pi_pulse_ns
parameters.inversion_pulse_amplitude = parameters.pi_amplitude
parameters.inversion_recovery_time_ns = 1500


sweep_value_min = 1000
sweep_value_max = 4000
sweep_value_step = 500

parameters.filename = f"Ni_bpyBr_C45_3p9K_T1_B0_" + \
                      "{:.1f}".format(parameters.B0_field).replace('.', 'p') + "_G" + \
                      "_Tdelay_from_" + "{:.3f}".format(sweep_value_min).replace('.', 'p') + "ns_to" + \
                      "{:.3f}".format(150).replace('.', 'p')+ "us_"
parameters.filename = f"Trensal_test_perp_T1_5K_"

#range_parameters = np.round(np.logspace(np.log10(1e3),np.log10(20e6),50)).astype(int)

range_parameters = np.round(np.logspace(np.log10(1e3),np.log10(20e6),60)).astype(int)




sweep = Sweep(
    experiment_class=InversionRecoveryExp,
    parameters=parameters,
    hardware=hardware,
    parameter_name="inversion_recovery_time_ns",
    #sweep_values=np.concatenate([np.linspace(0, 0.2, 80)])
    sweep_values= range_parameters

)

#np.concatenate([np.linspace(0, 0.5, 50),np.linspace(10e4, 10e5, 5),np.linspace(10e5, 10e6, 5),np.linspace(10e6, 10e7, 5)])
try:

    results = sweep.run()

except KeyboardInterrupt:

    print("\nExperiment interrupted by user.")

finally:

    print("Disposing hardware...")
    hardware.dispose()
    print("Hardware disposed.")