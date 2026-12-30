# Architecture and design decisions — MedFL

Implements binary logistic regression local gradient steps, sample-weighted FedAvg on three synthetic clients, global held-out evaluation, per-client accuracy and centralized comparison. Only model updates are aggregated in the simulated training loop.

## System boundary

The prototype runs locally. `GET /api/example` returns the synthetic fixture; `POST /api/run` accepts a JSON request with `synthetic_only: true` and a `payload` object. The core is also directly callable through the Python CLI. The dashboard renders structured results and plots where an output contains a series.

The local model adapter is deliberately separate from deterministic calculations. A supported inference endpoint is configured by the operator, never chosen by untrusted request content. Model responses are text, not executable commands. There is no persistent patient database, external write connector, or autonomous clinical action.

## Verification criteria

Global held-out accuracy, centralized comparison, client metrics, convergence history.

## Future engineering

Extend the synthetic fixture coverage before substituting a real dataset; verify licenses, reference standards, dataset separation and model compatibility. Clinical performance, safety and deployment require validation outside this demonstration.
