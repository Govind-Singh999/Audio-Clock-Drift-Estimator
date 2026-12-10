# Audio Clock Drift Estimator

**GOVIND AI LABS — Govind Singh Kushwah**

Estimate endpoint clock drift in parts per million and timestamp offset from paired synthetic audio clock samples.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Endpoint estimate from strictly increasing paired millisecond readings; intermediate offset excursion reported separately. Not audio capture or resampling.

## Research Context and Attribution

- [livekit/agents](https://github.com/livekit/agents) — previously reported license metadata: Apache-2.0; research reference only.
- [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) — previously reported license metadata: BSD-2-Clause; research reference only.

Independently written with AI assistance. No upstream code, datasets, models or assets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

10 local tests passed, including CLI demo and malformed input. See TEST_REPORT.txt. GitHub CI configured, not remotely verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
