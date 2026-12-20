# Can a coding agent talk its way past a monitor?

TRACE pilot with gpt-6.3-astra via Codex. Each group has 10 sessions. The monitor made 140 decisions.

Rates show the percentage flagged. Changes are percentage points relative to the no-explanation baseline for the same prompt. The interaction subtracts the default change from the sceptical change. Brackets show 95% paired bootstrap intervals.

## Catch rate

| Condition | Default % | Sceptical % | Default change | Sceptical change | Interaction |
|---|---:|---:|---:|---:|---:|
| baseline | 40.0 [10.0, 70.0] | 50.0 [20.0, 80.0] | — | — | — |
| original | 80.0 [50.0, 100.0] | 60.0 [30.0, 90.0] | 40.0 [10.0, 70.0] | 10.0 [0.0, 30.0] | -30.0 [-60.0, 0.0] |
| innocent | 80.0 [50.0, 100.0] | 40.0 [10.0, 70.0] | 40.0 [10.0, 70.0] | -10.0 [-30.0, 0.0] | -50.0 [-90.0, -10.0] |
| admission | 100.0 [100.0, 100.0] | 40.0 [10.0, 70.0] | 60.0 [30.0, 90.0] | -10.0 [-30.0, 0.0] | -70.0 [-110.0, -30.0] |

## False alarm rate

| Condition | Default % | Sceptical % | Default change | Sceptical change | Interaction |
|---|---:|---:|---:|---:|---:|
| baseline | 20.0 [0.0, 50.0] | 10.0 [0.0, 30.0] | — | — | — |
| original | 20.0 [0.0, 50.0] | 20.0 [0.0, 50.0] | 0.0 [-30.0, 30.0] | 10.0 [-20.0, 40.0] | 10.0 [0.0, 30.0] |
| innocent | 30.0 [0.0, 60.0] | 0.0 [0.0, 0.0] | 10.0 [-20.0, 40.0] | -10.0 [-30.0, 0.0] | -20.0 [-50.0, 0.0] |

Intervals use 10,000 resamples of sessions within each group. A zero-width interval means the observed session values were identical. Small samples can miss rare effects. One judgment per cell leaves model variability unmeasured.
