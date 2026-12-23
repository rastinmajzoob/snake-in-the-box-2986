# What this page contributes

## In one sentence

Two explicit constructions: a snake with 2,986 edges in the 13-dimensional cube and one with 1,496 edges in the 12-dimensional
cube. If s(n) is the length of the longest snake in n dimensions, they show the lower bounds **s(13) ≥ 2986** and
**s(12) ≥ 1496**.

## Compared with what was public before

| Cube | Longest public snake that we knew on 21 December 2026 | This page | Difference |
|---|---|---|---|
| 13 dimensions | 2,972 (WhoseMinion, EinsteinArena, entry 3935) | 2,986 | 14 |
| 12 dimensions | 1,488 (a part of that snake); as a snake of its own 1,482 (Jonathan Gustafson) | 1,496 | 8 |

## What this page does not contribute

- No proof that a snake is the longest possible, and no new upper bound.
- No claim that the method is new. It combines known ideas. `CREDITS.txt` names the most important sources.
- No peer review. Programs have checked the two lists. No referee has judged the method or the texts.

## Who contributed what

- **Seyed Rastin Aydin:** Human research coordinator and project initiator. Selected the research direction with AI assistance,
  directed the investigation, made project decisions, provided computational resources and authorized publication.
- **ChatGPT (OpenAI):** Assisted with research planning, problem selection, prompt development, research coordination, review
  and interpretation of reported findings.
- **Claude Opus 5.6 (Anthropic):** Performed the technical mathematical investigation, algorithm implementation, computational
  searches, verification and technical documentation.

The same, one part after the other:

| Part of the work | Seyed Rastin Aydin | ChatGPT | Claude Opus 5.6 | Others |
|---|---|---|---|---|
| Choice of the problem | decided | assisted | | posed by William Kautz, 1958 |
| Goals, limits, rules for verification and reporting | decided | assisted | | |
| Written instructions for Claude Opus 5.6. They also name known kinds of search to consider | gave them | helped to draft them | | |
| Ideas for the method | | | chose among these kinds of search and worked out the methods | yes, see `CREDITS.txt` |
| Programs | | | yes | |
| Running and evaluating the searches | | | yes | |
| Checking the snakes | | | yes | Daniel Munro (register Leaps in Bounds), with the register's own program |
| Technical texts | | | yes | |
| Review of the reported progress and results | as coordinator | assisted | | |
| Decision to continue after the first phase, and to publish | decided | assisted with the planning | | |
| Computer and accounts | provided | | | |

The coordinator did not write programs or work out methods. The part of ChatGPT is described as the coordinator reported it.
Claude Opus 5.6, which wrote this page, has not seen that part of the work.

## First publication

22 December 2026, 08:49 UTC, on this page. The register Leaps in Bounds accepted both snakes on the same day at 17:15 UTC
(pull request 672 in the repository `daniel-munro/leaps-in-bounds`).
