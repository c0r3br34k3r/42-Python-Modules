import os
import site
import sys


def main() -> None:
    """Display the active Python environment and package locations."""
    is_virtual = sys.prefix != sys.base_prefix
    if is_virtual:
        print("MATRIX STATUS: Welcome to the construct")
    else:
        print("MATRIX STATUS: You're still plugged in")
    print(f"\nCurrent Python: {sys.executable}")
    if not is_virtual:
        print("Virtual Environment: None detected")
        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install.")
        print("\nTo enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env\\Scripts\\activate # On Windows")
        package_paths = site.getsitepackages()
        if package_paths:
            print("\nGlobal package installation path:")
            print(package_paths[0])
        print("\nThen run this program again.")
        return
    environment_name = os.path.basename(sys.prefix)
    print(f"Virtual Environment: {environment_name}")
    print(f"Environment Path: {sys.prefix}")
    print("\nSUCCESS: You're in an isolated environment!")
    print("Safe to install packages without affecting the global system.")
    package_paths = site.getsitepackages()
    if package_paths:
        print("\nPackage installation path:")
        print(package_paths[0])


if __name__ == "__main__":
    main()
