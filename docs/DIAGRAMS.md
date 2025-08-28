# Diagrams (Mermaid)

## High-level Deployment

```mermaid
flowchart TD
subgraph Region A
  GW[API Gateway] --> AN[Prompt Analysis]
  GW --> RL[RL Engine]
  GW --> FB[Feedback]
  GW --> MT[Metrics]
end
GW <--> DB[(Store)]
```

## Class relations

```mermaid
classDiagram
class Policy{
  +rewrite(prompt) str
  +update(grad) void
}
class PPO{
  +train_step(batch) dict
}
Policy <|-- SimpleTemplatePolicy
PPO --> Policy
```
