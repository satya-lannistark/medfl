# MedFL

**Healthcare Intelligence Lab · v0.1.0 · Independent research prototype**

Federated learning simulation with heterogeneous synthetic hospital data.

> Research and engineering demonstration only. Synthetic inputs only. Not clinically validated, not a medical device, and not a substitute for clinical judgment. No UKDD data, code, infrastructure or proprietary assets are used.

## Implemented in this release

Implements binary logistic regression local gradient steps, sample-weighted FedAvg on three synthetic clients, global held-out evaluation, per-client accuracy and centralized comparison. Only model updates are aggregated in the simulated training loop.

**Model strategy:** Classical model to make federation mechanics auditable; Flower/Opacus integration is a future extension.

## Run locally

Requires Python 3.11+; Python 3.12 recommended.

```bash
python -m pip install -e ".[test]"
python -m lab
python -m lab --serve
```

Open [the local research console](http://127.0.0.1:8000) or [OpenAPI documentation](http://127.0.0.1:8000/docs). The console loads a fictional fixture, accepts explicitly confirmed synthetic input, and displays actual calculated output. No external API or paid service is required for the default run.

```bash
python -m unittest discover -s tests -v
python -m lab --input data/synthetic/example.json
```

## Architecture

```mermaid
flowchart TD
    A[Synthetic fixture] --> B[Input validation]
    B --> C[Project-specific computational core]
    C --> D[Structured result and provenance]
    D --> E[Local API and research console]
    C --> F[Unit and integration tests]
    F --> G[Reproducibility report]
```

- `lab/core.py`: independent implementation of the project workflow.
- `lab/api.py`: FastAPI endpoints and local dashboard.
- `lab/local_model.py`: local-only optional inference adapter.
- `data/synthetic/example.json`: inspectable fabricated input.
- `tests/`: behavior, API and adapter guard tests.
- `docs/`: design, data provenance and limitations.
- `benchmarks/`: actual default-run result; not a clinical or foundation-model benchmark.

## Evaluation

Global held-out accuracy, centralized comparison, client metrics, convergence history.

The build passed **8 automated tests** and the default synthetic experiment. See [verification](benchmarks/verification.json) and [actual experiment output](benchmarks/demo_result.json). Browser visual review and live foundation-model execution remain outstanding. Reproduce the included default experiment with the command above. Model outputs, if enabled, are unverified. Timing may vary by hardware.

## Optional model integration

See [model integration](docs/model-integration.md). Hosted medical models are not bundled; compatibility and actual model accuracy have **not** been established by the default release. The offline baseline works without weights.

## Limitations

Not a networked federated system, secure aggregation or differential privacy guarantee. All data is generated in one process. No real clinical data, diagnosis or privacy claim.

## About the Developer

**Satya Lannistark — Medical AI Engineer**

Independent research and engineering project within the Healthcare Intelligence Lab, exploring federated optimization, heterogeneous data simulation and reproducible client-level evaluation.

Development incorporates AI-assisted engineering tools. The repository includes executable synthetic demonstrations, automated tests and documented verification. The local software verification suite was executed by Satya Lannistark.

All experiments use synthetic data. No employer-owned research assets or confidential patient information are included.

[Portfolio](https://www.satyalannistark.de) · [GitHub](https://github.com/satya-lannistark) · [MIT License](LICENSE)
