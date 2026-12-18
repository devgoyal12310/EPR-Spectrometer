print("Start")

from InversionRecoveryExp import InversionRecoveryExp
from InversionRecoveryParameters import InversionRecoveryParameters
from EPRHardware import EPRHardware


parameters = InversionRecoveryParameters()

# Initialization of instruments
parameters.pulse_freq = 100e6
parameters.mw_freq = 9.6465
parameters.B0_field = 1934 # actual is 9.569394

hardware = EPRHardware(parameters) # Should be kept after frequencies
experiment = InversionRecoveryExp(parameters,hardware)

# Pulse sequence
parameters.envelope ="square" #square or gaussian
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
parameters.pi_by_two_amplitude = 0.051
parameters.pi_amplitude = 2*parameters.pi_by_two_amplitude

#Inversion Pulse Parameters

parameters.inversion_pulse_ns = 200
parameters.inversion_pulse_amplitude = 0.102
parameters.inversion_recovery_time_ns = 20e6

parameters.filename = f"inversion_Recovery"


# Run Experiment
result = experiment.run(True)
hardware.dispose()

print("End")