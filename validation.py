from src.utils.data_loader import DataLoader
from src.utils.orchestrator import MALREOrchestrator
import pandas as pd

def run_validation(sample_size=2000):
    print("Starting Logical Reasoning Validation...")

    train_path = "UNSW_NB15_training-set.parquet"
    test_path = "UNSW_NB15_testing-set.parquet"

    loader = DataLoader(train_path, test_path)
    # Silence GUI/Terminal outputs during validation to prevent overlap
    orchestrator = MALREOrchestrator(use_gui=None)

    # Load testing set
    df = loader.load_data(mode='testing')

    # Sample for validation (larger sample for statistical significance)
    df_sample = df.sample(n=sample_size, random_state=42)

    true_positives = 0
    false_positives = 0
    true_negatives = 0
    false_negatives = 0

    intent_counts = {}

    print(f"Validating logic engine against {sample_size} labeled samples...")

    for event in loader.stream_events(df_sample):
        ground_truth = event['label'] # 1 for attack, 0 for normal

        # Reset reasoning state for independent event validation
        # This prevents facts from event N leaking into event N+1
        orchestrator.reset_reasoner()

        inference_result, _ = orchestrator.process_event(event)
        inferred_attack = 1 if inference_result['intent'] != "Normal Activity" else 0

        intent = inference_result['intent']
        intent_counts[intent] = intent_counts.get(intent, 0) + 1

        if ground_truth == 1 and inferred_attack == 1:
            true_positives += 1
        elif ground_truth == 0 and inferred_attack == 1:
            false_positives += 1
        elif ground_truth == 0 and inferred_attack == 0:
            true_negatives += 1
        elif ground_truth == 1 and inferred_attack == 0:
            false_negatives += 1

    # Calculate Metrics
    accuracy = (true_positives + true_negatives) / sample_size
    precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
    recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) > 0 else 0

    print("\n" + "="*60)
    print("REASONING VALIDATION RESULTS")
    print("="*60)
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print("-" * 30)
    print("INTENT DISTRIBUTION:")
    for intent, count in intent_counts.items():
        print(f" - {intent}: {count}")
    print("-" * 30)
    print(f"Confusion Matrix: TP={true_positives}, FP={false_positives}, TN={true_negatives}, FN={false_negatives}")
    print("="*60)
    print("Validation Complete. The results demonstrate the alignment between formal logic and ground truth labels.")

if __name__ == "__main__":
    run_validation()
