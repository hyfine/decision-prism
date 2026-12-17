# Contributing to Decision Prism

Thank you for helping keep **Decision Prism** rigorous, up-to-date, and evidence-grounded!

## Evidence Rules for Pull Requests

1. **Primary sources only**: Every new model, paper, benchmark, or hosted API must include a direct verifiable primary URL (arXiv, Hugging Face, GitHub, or official vendor documentation).
2. **Assign an honest evidence grade**: `E1` (code/config verified), `E2` (official paper/card), `E3` (independent benchmark/audit), `H` (black-box hypothesis), or `U` (undisclosed). Never upgrade marketing claims or black-box probes into confirmed architecture facts.
3. **Never mix leaderboard versions**: Clearly tag whether a score comes from Decision Index `0.4.1`, Vision `0.4`, AA Decision Index `v2.1`, or an author self-report.
4. **Keep EN & ZH in sync**: Update `scripts/build_data.py` (optionally refresh live snapshots first with `python3 scripts/fetch_upstream.py`), then run the deterministic build & validation pipeline:

```bash
python3 scripts/build_all.py          # Offline rebuild + validate
# Or refresh live upstream leaderboards & ecosystem first:
python3 scripts/build_all.py --fetch
```

You can also invoke the in-repo AI maintenance skill at [`.github/skills/decision-prism-update/SKILL.md`](.github/skills/decision-prism-update/SKILL.md).

## What Contributions Are Most Welcome?

- Newly published arXiv papers on calibration, coherence, adversarial robustness, or System 1.5 escalation
- Controlled ablations comparing fine-tuned decision models against matched-backbone training-free option readouts
- Updated hardware latency / tail-latency (`p95`/`p99`) and subgroup ECE audits
- Corrections to broken links, version pins, or Chinese/English phrasing
