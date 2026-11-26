# Startup Research Ecosystem

Goal: continuously find the best niche + business model for a solo, zero-capital founder with no existing domain edge.

```
                    +-----------------+
                    |  Orchestrator   |  /research-cycle  /monitor  /weekly-brief
                    +--------+--------+
     +----------+-----------+-----------+-------------+
     v          v           v           v             v
 market-    demand-    competitor-  business-    red-team-
 scout      validator  analyst      model-       critic
 (find)     (is there  (who/where   designer     (try to kill)
            money?)    gap?)        (how to
                                    earn $0->$)
     +----------+-----------+-----------+-------------+
                            v
                   opportunity-ranker -> BACKLOG.md + alerts/
                            v
              field-experiment-planner (real customers, real $)

 signal-sentinel: runs on a schedule, watches the top opportunities, raises alerts
```

## Shared memory (the files are the system's brain)
| File | Purpose |
|------|---------|
| `PROFILE.md` | Constraints and ground truth; update as your situation changes |
| `RUBRIC.md` | Scoring weights, hard gates, alert thresholds |
| `BACKLOG.md` | Ranked opportunities (written only by the ranker) |
| `opportunities/` | One dossier per opportunity |
| `evidence/` | Raw quotes, links, data pulls, scout log |
| `alerts/` | Dated alerts, newest = most urgent |
| `reports/` | Cycle reports and weekly briefs |

## Use
- `/research-cycle` - full pipeline; optionally `/research-cycle logistics ops pain` to focus, or `/research-cycle OPP-003` to deepen one.
- `/monitor` - cheap watch; alerts only on material change (push notification).
- `/weekly-brief` - one-page decision memo.

## Always-on schedule (recommended)
| Cadence | Task | Prompt |
|---------|------|--------|
| Daily | Monitor | `/monitor` |
| Twice weekly | Discovery cycle | `/research-cycle` |
| Weekly (Mon) | Brief + focused deepening | `/weekly-brief` |

## The one rule that matters
Agents can narrow the field, but only paying customers validate it. Whatever tops the backlog, the next step is always `field-experiment-planner`, then real conversations and real money, even $50.
