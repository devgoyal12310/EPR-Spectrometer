import time

from HahnEchoExp import HahnEchoExp
from HahnEchoParameters import HahnEchoParameters
from EPRHardware import EPRHardware
from Sweep import Sweep
import numpy as np

parameters = HahnEchoParameters()

# Initialization of instruments
parameters.pulse_freq = 100e6
parameters.mw_freq = 9.6644 #GHz
parameters.B0_field = 2283 #Setting nothing. Just to record the parameter.

hardware = EPRHardware(parameters) # Should be kept after frequencies
#hardware.set_iq_offset(0.01628,-0.03015)

# Pulse sequence
parameters.envelope="square"
parameters.seq_offset_ns = 1000
parameters.pi_by_two_pulse_ns = 200
parameters.gap_len1_ns = 1200
parameters.pi_pulse_ns = parameters.pi_by_two_pulse_ns
parameters.trigger_offset_ns = 300
parameters.switch_pulse_ns = 1500


# Acquisition
parameters.shot_repetition_time_ns = 10e6
parameters.shots_number = 512

# MW amplitudes

parameters.pi_by_two_amplitude = 0.055 #0.5*parameters.pi_amplitude
parameters.pi_amplitude = 0.110 #0.35



parameters.filename= "Trensal_sample_2_5K_perp_sweep_"+\
                      "{:.4f}".format(parameters.mw_freq).replace('.', 'p') + "GHz_"

#range_parameter = np.round(np.logspace(np.log10(800),np.log10(6000),50)).astype(int)
range_parameter = np.concatenate([np.linspace(0.03,0.08,15)])

sweep = Sweep(
    experiment_class=HahnEchoExp,
    parameters=parameters,
    hardware=hardware,
    parameter_name="pi_by_two_amplitude",
    sweep_values = range_parameter)

try:

    results = sweep.run()

except KeyboardInterrupt:

    print("\nExperiment interrupted by user.")

finally:

    print("Disposing hardware...")
    hardware.dispose()
    print("Hardware disposed.")