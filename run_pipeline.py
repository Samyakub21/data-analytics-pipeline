import subprocess
import sys

SCRIPTS = [
    "init_db.py",
    "fetch_data.py",
    "load_to_db.py",
    "build_features.py",
    "query_returns.py",
    "plot_price.py",
    "plot_returns.py",
    "generate_report.py",
]

def run_script(script_name: str):
    print("\n" + "=" * 60)
    print(f"▶ Running: {script_name}")
    print("=" * 60)
    result = subprocess.run([sys.executable, script_name])
    if result.returncode != 0:
        print(f"❌ {script_name} failed with code {result.returncode}. Stopping pipeline.")
        sys.exit(result.returncode)
    else:
        print(f"✅ {script_name} completed successfully.")

def main():
    print("=" * 60)
    print("INFY Analytics Pipeline – Full Run")
    print("=" * 60)
    for script in SCRIPTS:
        run_script(script)
    print("\n🎉 Pipeline finished. Check infy_report.html and charts in the project folder.")

if __name__ == "__main__":
    main()
