# better-harness report

- Target model: `openai:kimi-k2.6`
- Better-agent model: `openai:kimi-k2.6`
- Baseline changed surfaces: `none`
- Final changed surfaces: `prompt`

| Split | Baseline | Final |
| --- | --- | --- |
| Train | `2/3` | `2/3` |
| Holdout | `0/2` | `0/2` |

## Iterations

- Iteration 1: accepted `iter-001`
  - Changed surfaces: `prompt`
  - Train: `2/3`
  - Holdout: `0/2`
  - Reason: improved combined score
- Iteration 2: rejected `iter-002`
  - Changed surfaces: `prompt, tools`
  - Train: `2/3`
  - Holdout: `0/2`
  - Reason: did not improve combined score
- Iteration 3: rejected `iter-003`
  - Changed surfaces: `prompt`
  - Train: `2/3`
  - Holdout: `0/2`
  - Reason: did not improve combined score
