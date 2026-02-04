import pandas as pd
import os

class DataLoader:
    def __init__(self, training_path, testing_path):
        self.training_path = training_path
        self.testing_path = testing_path
        self.allowed_features = [
            'proto', 'service', 'state', 'spkts', 'dpkts', 'sbytes', 'dbytes',
            'ct_src_dport_ltm', 'ct_dst_sport_ltm', 'is_ftp_login', 'attack_cat', 'label'
        ]

    def load_data(self, mode='testing'):
        path = self.training_path if mode == 'training' else self.testing_path
        if not os.path.exists(path):
            raise FileNotFoundError(f"Dataset not found at {path}")

        df = pd.read_parquet(path)
        # Filter only allowed features
        df = df[self.allowed_features]
        return df

    def stream_events(self, df):
        """Generator to simulate offline event stream"""
        for _, row in df.iterrows():
            yield row.to_dict()
