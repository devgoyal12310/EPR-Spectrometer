import subprocess
import sys
import time
from pathlib import Path

root = Path(__file__).resolve().parent
pulse_sequences = root / "Pulse Sequences"

scripts = [
    "Hahn Echo/sweep_parameters.py",
    "T1 sequence/sweep_parameters.py",
]

for i, script in enumerate(scripts):

    script_path = pulse_sequences / script

    print(f"\nRunning Experiment {i+1}/{len(scripts)}: {script}")

    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=root,
        check=True
    )

    print(f"Completed: {script}")

    time.sleep(2)

print("\nAll experiments completed successfully.")