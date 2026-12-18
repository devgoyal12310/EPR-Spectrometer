import time

from EDFSExp import EDFSExp
from EDFSParameters import EDFSParameters
from Hardware.HahnEchoHardware import HahnEchoHardware

parameters = EDFSParameters()

# Initialization of instruments
parameters.pulse_freq = 100e6
parameters.mw_freq = 9.696  # actual frequency = 9.569394

hardware = HahnEchoHardware(parameters) # Should be kept after frequencies
experiment = EDFSExp(parameters,hardware)

# Pulse sequence
parameters.envelope = "gaussian"  # square or gaussian - case insensitive
parameters.seq_offset_ns = 300
parameters.pi_by_two_pulse_ns = 400
parameters.gap_len1_ns = 5000
parameters.pi_pulse_ns = parameters.pi_by_two_pulse_ns
parameters.trigger_offset_ns = 00
parameters.switch_pulse_ns = 4000 # window width, centered 2 tau position

# Acquisition
parameters.shot_repetition_time_ns = 1e6
parameters.shots_number = 1024

# MW amplitudes
parameters.pi_by_two_amplitude = 0.02
parameters.pi_amplitude = 0.045 #2 * parameters.pi_by_two_amplitude
parameters.filename =f"N15C60_D25_{parameters.pulse_freq}_gaussian_test_"

# Run Experiment
result = experiment.run(True)
hardware.dispose()
print("End")