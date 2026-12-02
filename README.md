**English** · [Français](README.fr.md)

# Agent fleet dashboard

**One page shows every Claude Code session I run, on every machine: who is working, who is waiting for me, and why.**

![The dashboard, with demo data: sessions and what they wait for, shared workstations, the 7-day evaluation, then the next regeneration and the phone view](docs/demo.gif)

*The real page, filled with demo data. The interface is in French; the captions are in English. [French captions](docs/demo.fr.gif).*

> **Showcase repository.** The code and the data are private: they describe my sessions and the machines they run on. This repository holds the description, a capture of the real page and the architecture diagram. There is nothing to install.

## What it does

- **Sessions.** Every session on the server, the laptop, the desktop tower and the shared workstations, with its state (working, waiting, paused, machine unreachable), how long it has been in that state and a two-line summary: where it stands, what it needs from me.
- **Routing.** A request goes to the open session it concerns, or opens a new one with a model and a reasoning-effort level chosen by difficulty (simple, medium, hard).
- **Shared decisions.** A rule that applies everywhere is published once, then injected into every session, on every machine.
- **Checked claims.** Each message that announces a result is checked right after by a fresh agent that can only read. If it disputes the result, the session gets one chance to correct it.
- **Weekly report.** Every Monday at 8 am, one line per session; the measures are defined below.
- **Housekeeping.** Server sessions whose remote-control link has been cut for an hour are closed; the check runs every 10 minutes.

The page is regenerated every 5 minutes and is reachable only over Tailscale. It also shows the free memory of the server and the shared workstations with who has reserved them.

## Architecture

![Architecture: the owner asks the manager, which routes to the agent sessions; the sessions answer the owner, a fresh verifier inside each session checks its claims; the dashboard reads the sessions' state every 5 minutes and serves the page over Tailscale](docs/architecture.svg)

[Diagram in French](docs/architecture.fr.svg).

## What the weekly report measures

These are the definitions shown on the page itself (see the capture above).

| Measure | Definition |
|---|---|
| Autonomy | Share of the time the agent works rather than waits for an answer. |
| Nudges | Messages from me such as "so?", "continue", "go on". |
| Retractions | The agent goes back on something it had stated. |
| Disputes | The fresh verifier disputed a result the agent had announced. |
| Hand-backs | The agent hands control back, asking me for a test or an action. |

Automated pipeline steps are counted apart: they wait for their orchestrator, not for me.

## Status and limits

- **In service** since 29 October 2026.
- **The evaluation only reads conversations held on the server**: sessions on the laptop and the workstations show on the page but are not measured.
- **The verifier allows one correction.** It catches a claim that does not hold; it does not prove that an accepted claim is right.
- **Single owner.** The page, the routing and the report are built for one person; there is no multi-user view.
- **Interface in French only.**

## Stack

Python and cron (page, routing, summaries, report), TypeScript (Claude Code extensions for shared decisions and verification), tmux, Tailscale, plain HTML and CSS.

## Related projects

- [Agent session manager](https://github.com/anthohunt/agent-session-manager): the rounds of the sessions themselves (nudges, closing, delegation table).
- [Workstation fleet keeper](https://github.com/anthohunt/agent-fleet-keeper-showcase): hands out the shared workstations and repairs them.

---

**Anthony Hunt**, AI engineer in Albi, France · [Project page](https://ingevision.cloud/en/?p=pilotage-flotte) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)

Text and images © 2026 Anthony Hunt, all rights reserved; see [LICENSE](LICENSE).
