# AI-Cloud-Sentinel-Forensics

This repository is a small **synthetic-data anomaly-detection demonstration**.
It creates 100 generated rows with three numeric features, injects a few
extreme values, and fits scikit-learn's Isolation Forest to those same rows.

It does **not** ingest cloud audit logs, connect to a cloud provider, monitor a
live stream, identify a real incident, or produce a forensic report. The
printed outliers are model results from synthetic data, not evidence of
attacks or “critical anomalies.”

## Requirements

- Python 3.9+
- NumPy 1.26+
- pandas 2.2+
- scikit-learn 1.5+

Install the declared dependencies in an isolated environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

```powershell
python sentinel_ai.py
```

The generated dataset is reproducible with a fixed seed and fixed UTC
timestamps. The default run is offline and does not read local or cloud logs.

## Tests

```powershell
python -m unittest discover -s tests -v
```

The source-compilation check uses only the standard library. The synthetic
dataset and Isolation Forest tests run when all declared libraries are already
installed; they are skipped otherwise. Tests do not install dependencies.

## Limitations

This is a compact learning demo, not cloud forensics, a production detector, or
a validated security control. The synthetic values, feature selection, and
contamination setting do not establish real-world detection quality.
