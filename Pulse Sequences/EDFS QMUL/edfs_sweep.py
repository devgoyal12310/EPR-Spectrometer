import time

from EDFSExp import EDFSExp
from EDFSParameters import EDFSParameters
from EPRHardware import EPRHardware
from Sweep import Sweep
from EPRControl.EPRAPI import EPRAPI

import numpy as np

parameters = EDFSParameters()
EPR = EPRAPI()

# Initialization of instruments
parameters.pulse_freq = 100e6
parameters.mw_freq = 9.6625

hardware = EPRHardware(parameters) # Should be kept after frequencies


#hardware.set_iq_offset(0.01628,-0.03015)
# Pulse sequence
parameters.envelope="square"
parameters.seq_offset_ns = 1000
parameters.pi_by_two_pulse_ns = 200
parameters.gap_len1_ns = 1200
parameters.pi_pulse_ns = parameters.pi_by_two_pulse_ns
parameters.trigger_offset_ns = 100
parameters.switch_pulse_ns = 1000


# Acquisition
parameters.shot_repetition_time_ns = 5e6
parameters.shots_number = 4096

# MW amplitudes
parameters.pi_by_two_amplitude = 0.055
parameters.pi_amplitude = 2*parameters.pi_by_two_amplitude
parameters.filename =f"Trensal_sample_2_EDFS_test_5K_"


sweep = Sweep(
    experiment_class=EDFSExp,
    parameters=parameters,
    hardware=hardware,
    parameter_name="B_field",
    sweep_values= np.linspace(2250,2300,15),
    magnet = EPR
)

try:

    results = sweep.run()

except KeyboardInterrupt:

    print("\nExperiment interrupted by user.")

finally:

    print("Disposing hardware...")
    hardware.dispose()
    print("Hardware disposed.")