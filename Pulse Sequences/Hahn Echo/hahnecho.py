from HahnEchoExp import HahnEchoExp
from HahnEchoParameters import HahnEchoParameters
from EPRHardware import EPRHardware

parameters = HahnEchoParameters()

# Initialization of instruments
parameters.pulse_freq = 20e6
parameters.mw_freq =9.684243  #9.6932 + 97.9250*1e-3
parameters.B0_field = 3381.2 # Gauss. Set Nothing but for the record


hardware = EPRHardware(parameters) # Should be kept after frequencies
experiment = HahnEchoExp(parameters,hardware)


hardware.set_iq_offset(0.01628,-0.03015)

# Pulse sequence
parameters.envelope="gaussian"
parameters.seq_offset_ns = 1000
parameters.pi_by_two_pulse_ns = 500
parameters.gap_len1_ns = 6000
parameters.pi_pulse_ns = parameters.pi_by_two_pulse_ns
parameters.trigger_offset_ns = 0
parameters.switch_pulse_ns = 13000


# Acquisition
parameters.shot_repetition_time_ns = 1e6
parameters.shots_number = 700

# MW amplitudes

parameters.pi_amplitude = 0.0335#0.6 #0.75
parameters.pi_by_two_amplitude =0.5*parameters.pi_amplitude


parameters.filename ="N14C60_mainB_Q120_clip_mI_0_" +\
                    "{:.1f}".format(parameters.B0_field).replace('.','p') + "G_" +\
                    "{:.4f}".format(parameters.mw_freq).replace('.', 'p') + "GHz_"


print("HI")
result = experiment.run(True)
hardware.dispose()

print("End")