# better-harness report

- Target model: `openai:deepseek-v4-flash`
- Better-agent model: `openai:deepseek-v4-flash`
- Baseline changed surfaces: `none`
- Final changed surfaces: `middleware_registration, prompt`

| Split | Baseline | Final |
| --- | --- | --- |
| Train | `2/4` | `4/4` |
| Holdout | `3/4` | `4/4` |

## Iterations

- Iteration 1: accepted `iter-001`
  - Changed surfaces: `middleware_registration, prompt`
  - Train: `4/4`
  - Holdout: `4/4`
  - Reason: improved combined train + holdout pass count
