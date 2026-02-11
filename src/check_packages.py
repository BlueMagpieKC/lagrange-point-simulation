import sys
import subprocess

# =========================================
# List of required packages
# =========================================
PACKAGES = [
    "pandas",
    "scipy",
    "numpy",
    "matplotlib",
    "ipywidgets"
]

def check_and_install_packages(package_list):
    """
    Checks for a list of packages and tries to install them using pip if they are not found.
    """
    print("--- Starting Package Check ---")
    all_installed = True
    for package in package_list:
        try:
            __import__(package)
            print(f"[OK] '{package}' is already installed.")
        except ImportError:
            all_installed = False
            print(f"[MISSING] '{package}' is not installed. Attempting to install...")
            try:
                # Use the current python executable to run pip
                subprocess.check_call([sys.executable, "-m", "pip", "install", package])
                print(f"  [SUCCESS] Successfully installed '{package}'.")
            except subprocess.CalledProcessError as e:
                print(f"  [ERROR] Failed to install '{package}'. Error: {e}")
                print(f"  Please try installing it manually in your conda environment '{sys.prefix}'.")

    print("--- Package Check Complete ---")
    if all_installed:
        print("All required packages are installed.")

if __name__ == "__main__":
    check_and_install_packages(PACKAGES)
