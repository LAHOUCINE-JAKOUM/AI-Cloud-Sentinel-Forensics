import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import datetime

# 1. Generate deterministic synthetic network and system observations
def generate_synthetic_logs(seed=42):
    rng = np.random.default_rng(seed)
    start_time = datetime.datetime(2026, 1, 1, tzinfo=datetime.timezone.utc)
    data = {
        'timestamp': [
            start_time + datetime.timedelta(minutes=index) for index in range(100)
        ],
        'login_attempts': rng.integers(1, 5, 100).tolist(),
        'data_transfer_mb': rng.uniform(10, 500, 100).tolist(),
        'remote_connections': rng.integers(1, 10, 100).tolist()
    }
    
    # Injecting Anomalies (Simulated Attacks)
    data['login_attempts'][15] = 45          # Brute Force Scenario
    data['data_transfer_mb'][72] = 8500      # Data Exfiltration Scenario
    data['remote_connections'][33] = 95      # Unusual Remote Access
    
    return pd.DataFrame(data)

# 2. AI Engine for Anomaly Detection
def detect_threats(df):
    # Using Isolation Forest for unsupervised outlier detection
    model = IsolationForest(contamination=0.05, random_state=42)
    result = df.copy()
    features = result[['login_attempts', 'data_transfer_mb', 'remote_connections']]
    
    result['anomaly_score'] = model.fit_predict(features)
    
    # -1 represents an anomaly detected by the model
    return result[result['anomaly_score'] == -1].copy()

# 3. Execution & Reporting
if __name__ == "__main__":
    print("--- Starting synthetic-data anomaly demo ---")
    print("This run does not ingest cloud logs or perform live monitoring.")
    
    logs_df = generate_synthetic_logs()
    threats = detect_threats(logs_df)
    
    print(f"[*] Analysis Complete.")
    print(f"[*] Total Events Scanned: {len(logs_df)}")
    print(f"[*] Synthetic observations flagged by the model: {len(threats)}")
    
    if not threats.empty:
        print("\n--- Flagged synthetic observations ---")
        print(threats[['timestamp', 'login_attempts', 'data_transfer_mb', 'remote_connections']])
