import argparse
import sys
import os
from main import main as run_simulation
from validation import run_validation
from calibrate import run_calibration

def print_banner():
    banner = """
    ==================================================================
    MALRE: Multi-Agent Logical Reasoning Ecosystem
    Intent-Centric Cyber Defense Evaluation Framework
    ==================================================================
    """
    print(banner)

def main():
    print_banner()
    parser = argparse.ArgumentParser(description="MALRE Evaluation Framework Runner")
    parser.add_argument(
        "mode",
        choices=["simulate", "validate", "calibrate", "dashboard", "robustness", "all"],
        help="Mode to run the ecosystem in"
    )
    parser.add_argument(
        "--samples",
        type=int,
        default=500,
        help="Number of samples to process (default: 500)"
    )

    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)

    args = parser.parse_args()

    if args.mode == "simulate":
        print(f"[*] Launching Visual Evaluation Framework ({args.samples} samples)...")
        run_simulation(sample_size=args.samples)

    elif args.mode == "validate":
        print(f"[*] Starting Logic Reasoning Validation suite ({args.samples} samples)...")
        run_validation(sample_size=args.samples)

    elif args.mode == "calibrate":
        print(f"[*] Deriving statistical thresholds from training data...")
        run_calibration()

    elif args.mode == "robustness":
        print("[*] Running Swarm Robustness Analysis...")
        from robustness import run_robustness_suite
        run_robustness_suite(sample_size=args.samples)

    elif args.mode == "dashboard":
        print("[*] Launching Academic Research Dashboard...")
        import subprocess
        try:
            subprocess.run(["streamlit", "run", "dashboard.py"], check=True)
        except KeyboardInterrupt:
            print("\n[*] Dashboard closed.")
        except Exception as e:
            print(f"[!] Error launching dashboard: {e}")

    elif args.mode == "all":
        print("[*] RUNNING COMPLETE RESEARCH LIFECYCLE")
        print("-" * 40)
        print("[1/5] Calibrating Multi-Agent Rules...")
        run_calibration()

        print(f"\n[2/5] Validating Logical Reasoning Accuracy ({args.samples} samples)...")
        run_validation(sample_size=args.samples)

        print(f"\n[3/5] Executing Swarm Robustness Suite ({args.samples} samples)...")
        from robustness import run_robustness_suite
        run_robustness_suite(sample_size=args.samples)

        print("\n[4/5] Generating Publication-Grade Figures...")
        from generate_plots import generate_publication_plots
        generate_publication_plots()

        print(f"\n[5/5] Launching Visual Evaluation Framework ({args.samples} samples)...")
        run_simulation(sample_size=args.samples)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[!] Execution interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n[CRITICAL ERROR] {e}")
        sys.exit(1)
