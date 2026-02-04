from src.utils.data_loader import DataLoader
import pandas as pd
import numpy as np

def run_calibration():
    print("Starting Rule Calibration using Training Set...")

    train_path = "UNSW_NB15_training-set.parquet"
    test_path = "UNSW_NB15_testing-set.parquet"

    loader = DataLoader(train_path, test_path)

    # Load training set specifically for calibration
    print(f"Loading training data: {train_path}")
    df = loader.load_data(mode='training')

    # Analyze features for calibration
    features_to_calibrate = ['ct_src_dport_ltm', 'ct_dst_sport_ltm', 'spkts', 'sbytes']

    calibration_results = {}

    print("\n--- Statistical Analysis for Threshold Calibration ---")
    for feat in features_to_calibrate:
        normal = df[df['label'] == 0][feat]
        attack = df[df['label'] == 1][feat]

        # We want to find a threshold that minimizes False Positives (Normal classified as Attack)
        # while capturing a significant portion of Attacks.
        # A simple heuristic: 95th percentile of Normal activity.
        threshold = normal.quantile(0.95)

        calibration_results[feat] = threshold

        print(f"Feature: {feat}")
        print(f"  Normal Mean: {normal.mean():.2f}, 95th%: {threshold:.2f}")
        print(f"  Attack Mean: {attack.mean():.2f}")
        print(f"  Recommended Threshold: {threshold:.2f}")
        print("-" * 20)

    # Analyze state/service mappings
    print("\n--- State/Service Correlation ---")
    state_attack = df.groupby('state')['label'].mean().sort_values(ascending=False)
    print("Attack probability by state (Top 5):")
    print(state_attack.head(5))

    # Save to JSON for autonomous integration
    import json
    config_path = "threshold_config.json"
    with open(config_path, 'w') as f:
        json.dump(calibration_results, f, indent=4)

    print(f"\nCalibration Complete. Thresholds saved to '{config_path}'.")
    print("Agents will now autonomously load these values.")

if __name__ == "__main__":
    run_calibration()
