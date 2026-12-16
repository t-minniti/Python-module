import sys
import importlib
try:
    import pandas as pd
except ImportError:
    pd = None


def check_libs() -> bool:
    print("Checking dependencies:")
    all_ok = True
    libs = {
        "pandas": "- Data manipulation ready",
        "numpy": "- Numerical computation ready",
        "matplotlib": "- Visualization ready"
    }
    for lib, description in libs.items():
        try:
            module = importlib.import_module(lib)
            print(f"[OK] {lib} ({module.__version__}) {description}")
        except ImportError:
            print(f"[MISSING] {lib} is not installed")
            all_ok = False
    return all_ok


def generate_data() -> "pd.DataFrame":
    import numpy as np
    return pd.DataFrame(np.random.rand(1000), columns=["Value"])


def generate_visualization(data: "pd.DataFrame") -> None:
    import matplotlib.pyplot as plt
    plt.hist(data["Value"])
    plt.savefig("matrix_analysis.png")
    plt.close()
    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


def compare_managers() -> None:
    print("\nPip vs Poetry:")
    print("pip: uses requirements.txt, installs in the current "
          "environment")
    print("Poetry: uses pyproject.toml and poetry.lock, "
          "manages its own environment")
    print(f"Python environment: {sys.prefix}")
    print("Installed versions:")
    for lib in ("pandas", "numpy", "matplotlib"):
        version = importlib.import_module(lib).__version__
        print(f"  {lib}: {version}")


def main() -> None:
    print("\nLOADING STATUS: Loading programs...\n")
    if not check_libs():
        print("""
Missing dependencies! Install them with:

With pip:
pip install -r requirements.txt

With Poetry:
poetry install
poetry run python loading.py
            """)
        sys.exit(1)

    print("\nAnalyzing Matrix data...")
    data = generate_data()
    print(f"Processing {len(data)} data points...")
    print("Generating visualization...\n")
    generate_visualization(data)
    compare_managers()


if __name__ == "__main__":
    main()
