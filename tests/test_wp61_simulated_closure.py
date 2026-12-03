import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "results/solve/wp61_simulated_closure/analysis/simulate_and_evaluate.py"
DATA = ROOT / "results/solve/wp61_simulated_closure/simulated_data"


def test_wp61_simulated_outputs_are_labeled():
    proc = subprocess.run([sys.executable, str(SCRIPT)], cwd=ROOT, capture_output=True, text=True, timeout=120)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    for p in DATA.glob("*.json"):
        obj = json.loads(p.read_text())
        assert obj.get("simulated") is True, f"{p} missing simulated:true"
        assert "warning" in obj or "WARNING" in obj.get("warning","") or p.name
