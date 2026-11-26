---
description: Lightweight always-on check. Runs signal-sentinel and notifies on material findings only.
---

1. Launch the `signal-sentinel` agent.
2. If its final line is `ALERTS: none`, do nothing else and end the turn quietly (no summary, no notification).
3. Otherwise read the new files in `research/alerts/`. Send a push notification (PushNotification tool, load it via ToolSearch if needed) with one short line per HIGH/URGENT/KILL alert, then commit with `research: alert <date>`.
4. If an alert is HIGH or URGENT, also launch `red-team-critic` on the affected opportunity and `opportunity-ranker` to refresh `research/BACKLOG.md`.
