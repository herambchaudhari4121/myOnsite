# System Architecture

This MVP follows a **modular microservices-inspired** layout but runs as a single process for simplicity.

- `api_gateway`: Exposes REST, orchestrates the end-to-end flow.
- `prompt_analysis`: Extracts structure/intent, computes quality indicators.
- `rl_engine`: Learns/rewrites prompts to maximize downstream metrics (skeleton PPO loop).
- `feedback`: Ingests human/auto feedback; runs preference learning (Bradley–Terry).
- `metrics`: A/B testing utilities, effect size, bootstrap p-values, real-time counters.
- `common`: Shared Pydantic schemas, config, logging, reward composition.

Data flow (Mermaid):

```mermaid
flowchart LR
U[User] -->|POST /optimize_prompt| G[API Gateway]
G --> A[Prompt Analysis]
A --> R[RL Engine]
R --> F[Feedback/Scoring]
F --> M[Metrics/AB]
M --> G
G --> U
```
