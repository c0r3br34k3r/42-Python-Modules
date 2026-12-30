import importlib
from typing import Any


def load_package(name: str) -> Any | None:
    """Import a requested package or return None when it is unavailable."""
    try:
        return importlib.import_module(name)
    except ImportError:
        return None


def compare_package_versions(packages: dict[str, Any]) -> None:
    """Display the versions of installed packages."""
    print("Package versions:")
    for name, package in packages.items():
        version = getattr(package, "__version__", "unknown")
        print(f"{name}: {version}")
    print(
        "pip installs from requirements.txt; "
        "Poetry installs from pyproject.toml."
    )


def analyze_matrix_data(numpy: Any, pandas: Any, matplotlib: Any) -> None:
    """Generate, analyze, and plot data using the requested packages."""
    values = numpy.random.default_rng(42).normal(100, 15, 1000)
    frame = pandas.DataFrame({"matrix_signal": values})
    print("Analyzing Matrix data...")
    print(f"Processing {len(frame)} data points...")
    print(f"Mean signal: {frame['matrix_signal'].mean():.2f}")
    print("Generating visualization...")
    matplotlib.use("Agg")
    pyplot: Any = importlib.import_module("matplotlib.pyplot")
    pyplot.figure()
    pyplot.plot(frame["matrix_signal"])
    pyplot.title("Matrix Signal Analysis")
    pyplot.xlabel("Data point")
    pyplot.ylabel("Signal")
    pyplot.savefig("matrix_analysis.png")
    pyplot.close()
    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


def main() -> None:
    """Check dependencies and run the Matrix data analysis."""
    print("LOADING STATUS: Loading programs...\n")
    package_names = ("pandas", "numpy", "matplotlib")
    packages: dict[str, Any] = {}
    missing: list[str] = []
    print("Checking dependencies:")
    for name in package_names:
        package = load_package(name)
        if package is None:
            missing.append(name)
            print(f"[MISSING] {name}")
        else:
            packages[name] = package
            version = getattr(package, "__version__", "unknown")
            print(f"[OK] {name} ({version}) - package ready")
    if missing:
        print("\nInstall dependencies with pip install -r requirements.txt")
        print("Or install the Poetry project with poetry install.")
        return
    compare_package_versions(packages)
    analyze_matrix_data(
        packages["numpy"], packages["pandas"], packages["matplotlib"]
    )


if __name__ == "__main__":
    main()
