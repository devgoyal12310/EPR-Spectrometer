from idlelib.pyshell import use_subprocess

print("Start")

from CPMGExp import CPMGExp
from CPMGParameters import CPMGParameters
from EPRHardware import EPRHardware
from Sweep import Sweep
import numpy as np

parameters = CPMGParameters()
for i in [1,2,3]:
    for rf_amp in np.array([0.2]):
        # Keep hardware declaration and experiment after mw_freq is defined
        parameters.pulse_freq = 20e6
        parameters.mw_freq = 9.68380
        parameters.B0_field = 3381.2 #Setting nothing. Just to record the parameter.
        # Control it in magnetcontrol

        hardware = EPRHardware(parameters)
        experiment = CPMGExp(parameters,hardware)
        hardware.set_iq_offset(0.01628,-0.03015)

        # Pulse sequence
        parameters.envelope = "gaussian"
        parameters.seq_offset_ns = 2000
        parameters.pi_by_two_pulse_ns = 500
        parameters.gap_len1_ns = 6500
        parameters.pi_pulse_ns = parameters.pi_by_two_pulse_ns
        parameters.trigger_offset_ns = 00
        parameters.switch_pulse_ns = 12000


        # Acquisition
        parameters.shot_repetition_time_ns = 1e6
        parameters.shots_number = 700

        # MW amplitudes
        parameters.pi_by_two_amplitude = 0.01675
        parameters.pi_amplitude = 0.0335

        parameters.cpmg_pulse_ns = parameters.pi_by_two_pulse_ns
        parameters.cpmg_pulse_amplitude = parameters.pi_amplitude
        parameters.cpmg_count = 11 #11
        parameters.cpmg_gap_len_ns = 2*parameters.gap_len1_ns
        parameters.cpmg_detection_bool = True #True = intermediate gates open over multipulse / Flase - closed.

        # RF Section:
        parameters.rf_amp = rf_amp
        parameters.rf_phase= 0 # \+phi, deg. sin (x+phi)
        parameters.rf_freq_fac = 1
        parameters.rf_frequency = parameters.rf_freq_fac*(1/(4*parameters.gap_len1_ns+2*parameters.cpmg_pulse_ns))*1e9 #Hz

        #sweep_value_min = 3500
        #sweep_value_max = 11000
        #sweep_value_step = 100 #100ns = 5 MHz
        sweep_value_min = 0.0*(1/(4*parameters.gap_len1_ns+2*parameters.cpmg_pulse_ns))*1e9
        sweep_value_max = 2.0*(1/(4*parameters.gap_len1_ns+2*parameters.cpmg_pulse_ns))*1e9
        sweep_value_step = 0.01*(1/(4*parameters.gap_len1_ns+2*parameters.cpmg_pulse_ns))*1e9

        parameters.filename = f"N14C60_mainB_xmxmx_tau_avg_" + \
                              "{:.0f}".format(i).replace('.', 'p') +\
                              "{:.2f}".format(parameters.gap_len1_ns*1e-3).replace('.', 'p') + \
                              "us_cpmg_" + \
                              "{:.0f}".format(parameters.cpmg_count).replace('.', 'p') + "_" + \
                              "rf_0p2V_" + "{:.3f}".format(parameters.rf_amp).replace('.', 'p') + \
                              "_rf_freq_from_" + "{:.2f}".format(sweep_value_min*1e-3).replace('.', 'p') + "_to_" + \
                              "{:.2f}".format(sweep_value_max*1e-3).replace('.', 'p')+ "_"

        sweep = Sweep(
            experiment_class=CPMGExp,
            parameters=parameters,
            hardware=hardware,
            parameter_name="rf_frequency",
            sweep_values=np.concatenate([
                            np.arange(sweep_value_min, sweep_value_max + sweep_value_step, sweep_value_step)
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

