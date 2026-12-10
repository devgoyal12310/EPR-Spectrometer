import time

from InversionRecoveryExp import InversionRecoveryExp
from InversionRecoveryParameters import InversionRecoveryParameters
from EPRHardware import EPRHardware
#from EPRHardware import HahnEchoHardware
from Sweep import Sweep
import numpy as np

parameters = InversionRecoveryParameters()



# Initialization of instruments
parameters.mw_freq = 9.6847 #9.68956
parameters.B0_field = 3381.8 #Setting nothing. Just to record the parameter.
parameters.pulse_freq = 100e6


hardware = EPRHardware(parameters) # Should be kept after frequencies
hardware.set_iq_offset(0.01628,-0.03015)
experiment = InversionRecoveryExp(parameters,hardware)

# Pulse sequence
parameters.envelope = 'gaussian'
parameters.seq_offset_ns = 800
parameters.pi_by_two_pulse_ns = 500
parameters.gap_len1_ns = 5500
parameters.pi_pulse_ns = parameters.pi_by_two_pulse_ns
parameters.trigger_offset_ns = 000
parameters.switch_pulse_ns = 9000

# Acquisition
parameters.shot_repetition_time_ns = 1e6
parameters.shots_number = 1024
parameters.data_start = 1
parameters.data_stop = 5000

# MW amplitudes
parameters.pi_amplitude = 0.034 #0.032
parameters.pi_by_two_amplitude = 0.034*0.5


#Inversion Pulse Parameters

parameters.inversion_pulse_ns = parameters.pi_pulse_ns
parameters.inversion_pulse_amplitude = parameters.pi_amplitude
parameters.inversion_recovery_time_ns = 30000


sweep_value_min = 0
sweep_value_max = 0.064
sweep_value_step = 0.0005

parameters.filename = f"N14C60_mainB_Q120_clip_pulse_nut_fine_" + \
                      "{:.1f}".format(parameters.B0_field).replace('.', 'p') + "_G" + \
                      "_amp_from_" + "{:.4f}".format(sweep_value_min).replace('.', 'p') + "_to" + \
                      "{:.4f}".format(sweep_value_max).replace('.', 'p')+ "_"

sweep = Sweep(
    experiment_class=InversionRecoveryExp,
    parameters=parameters,
    hardware=hardware,
    parameter_name="inversion_pulse_amplitude",
    #sweep_values=np.concatenate([np.linspace(0, 0.2, 80)])
    sweep_values=np.concatenate([
        np.arange(sweep_value_min, sweep_value_max+sweep_value_step, sweep_value_step),


    ])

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