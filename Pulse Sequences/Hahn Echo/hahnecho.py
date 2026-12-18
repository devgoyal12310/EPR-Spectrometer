from HahnEchoExp import HahnEchoExp
from HahnEchoParameters import HahnEchoParameters
from EPRHardware import EPRHardware

parameters = HahnEchoParameters()

# Initialization of instruments
parameters.pulse_freq = 100e6
parameters.mw_freq = 9.6625 #9.6932
parameters.B0_field = 2283

hardware = EPRHardware(parameters) # Should be kept after frequencies
experiment = HahnEchoExp(parameters,hardware)


#hardware.set_iq_offset(0.01628,-0.03015)

# Pulse sequence
parameters.envelope="square"
parameters.seq_offset_ns = 1000
parameters.pi_by_two_pulse_ns = 200
parameters.gap_len1_ns = 1200
parameters.pi_pulse_ns = parameters.pi_by_two_pulse_ns
parameters.trigger_offset_ns = 100 # Use 100 or more
parameters.switch_pulse_ns = 1500


# Acquisition
parameters.shot_repetition_time_ns = 5e6
parameters.shots_number = 1024

# MW amplitudes
parameters.pi_by_two_amplitude = 0.055 #0.5*parameters.pi_amplitude
parameters.pi_amplitude = 2*parameters.pi_by_two_amplitude #0.6 #0.75


parameters.filename= "Trensal_sample_2_5K_test_"+\
                      "{:.4f}".format(parameters.mw_freq).replace('.', 'p') + "GHz_"

print("HI")
result = experiment.run(True)
hardware.dispose()

print("End")