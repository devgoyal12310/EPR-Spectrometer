import time

from HahnEchoExp import HahnEchoExp
from HahnEchoParameters import HahnEchoParameters
from EPRHardware import EPRHardware
from Sweep import Sweep
import numpy as np


parameters = HahnEchoParameters()


# Initialization of instruments
parameters.pulse_freq = 100e6
parameters.mw_freq = 9.6847 #GHz
parameters.B0_field = 3388.3 #Setting nothing. Just to record the parameter.

hardware = EPRHardware(parameters) # Should be kept after frequencies
hardware.set_iq_offset(0.01628,-0.03015)

# Pulse sequence
parameters.envelope="gaussian"
parameters.seq_offset_ns = 1000
parameters.pi_by_two_pulse_ns = 500
parameters.gap_len1_ns = 3000
parameters.pi_pulse_ns = parameters.pi_by_two_pulse_ns
parameters.trigger_offset_ns = 00
parameters.switch_pulse_ns = 8000


# Acquisition
parameters.shot_repetition_time_ns = 2e6
parameters.shots_number = 1024

# MW amplitudes
parameters.pi_amplitude = 0.032 #0.35
parameters.pi_by_two_amplitude = 0.032*0.5 #0.5*parameters.pi_amplitude



sweep_value_min = 2000
sweep_value_max = 10000
sweep_value_step = 1000


parameters.filename =f"N14C60_mainB_Q120_clip_T2_mI_m1_" + \
                     "B0_" + "{:.2f}".format(parameters.B0_field).replace('.', 'p') +"_G_"+ \
                     "tau_from_" + "{:.2f}".format(sweep_value_min*1e-3).replace('.', 'p') + "_to_" + \
                     "{:.2f}".format(250000*1e-3).replace('.', 'p') + "_us_"


sweep = Sweep(
    experiment_class=HahnEchoExp,
    parameters=parameters,
    hardware=hardware,
    parameter_name="gap_len1_ns",
    sweep_values=np.concatenate([
        np.arange(2000, 20001, 1000),
        np.arange(22000, 50001, 2000),
        np.arange(55000, 100001, 5000),
        np.arange(110000, 150001, 10000),
        np.array([175000, 200000, 225000, 250000])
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