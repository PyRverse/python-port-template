"""Keep the documented teaching example runnable."""

import subprocess
import sys
from pathlib import Path


def test_input_contract_walkthrough() -> None:
    script = Path(__file__).resolve().parents[1] / "examples" / "input_contract.py"
    result = subprocess.run(
        [sys.executable, str(script)], capture_output=True, text=True, check=True
    )

    assert result.stdout.splitlines() == [
        "Iterator: (-2.0, -1.0, 3.0)",
        "Constant: (0.0, 0.0, 0.0)",
        "Empty: ValueError (there is no arithmetic mean).",
    ]
    assert result.stderr == ""
