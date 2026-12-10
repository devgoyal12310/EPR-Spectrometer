from FIDExp import FIDExp
from FIDParameters import FIDParameters
from EPRHardware import EPRHardware

parameters = FIDParameters()

# CREATE NEW FOLDER FOR FID FOR THE FIRST TIME

# Initialization of instruments
parameters.pulse_freq = 0e6
parameters.mw_freq = 9.701 #9.6932

hardware = EPRHardware(parameters) # Should be kept after frequencies
experiment = FIDExp(parameters,hardware)


hardware.set_iq_offset(0.01628,-0.03015)

# E field Sequence
parameters.e_field = True  # True for on, False for off
parameters.e_field_type = "fid"  # Coincident with pulse or fid
parameters.e_field_offset = 100

# Pulse sequence
parameters.envelope="gaussian"
parameters.seq_offset_ns = 1000
parameters.pi_by_two_pulse_ns = 300
parameters.trigger_offset_ns = 100
parameters.switch_pulse_ns = 300


# Acquisition
parameters.shot_repetition_time_ns = 1e6
parameters.shots_number = 32

# MW amplitudes

parameters.pi_by_two_amplitude = 0.2 #0.5*parameters.pi_amplitude


parameters.filename ="Ni_bpyBr_C45_7p0K_test_" +\
                      "{:.4f}".format(parameters.mw_freq).replace('.', 'p') + "GHz_"
parameters.filename= "Dev_test_"

print("HI")
result = experiment.run(True)
hardware.dispose()

print("End")