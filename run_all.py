"""Re-run the whole project with one command:  python run_all.py

1. executes the notebook (no Jupyter needed) and saves their outputs, figures and tables;
2. runs the repository checks in tests/check_repo.py.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from execute_notebook import main as execute_notebooks  # noqa: E402


def main() -> int:
    print("Step 1/2: executing the notebook ...")
    status = execute_notebooks(["--all"])
    if status != 0:
        print("The notebook failed; see the message above.")
        return status
    print("\nStep 2/2: running the repository checks ...")
    return subprocess.call([sys.executable, str(ROOT / "tests" / "check_repo.py")])


if __name__ == "__main__":
    sys.exit(main())
