# Earnings Agent

[![License](https://img.shields.io/badge/license-MIT-2EE89A)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9+-2EE89A)](https://python.org)
[![VEROQ](https://img.shields.io/badge/powered%20by-VEROQ-2EE89A)](https://veroq.ai)

Autonomous earnings tracking agent -- monitors upcoming reports and analyzes results. Powered by [VEROQ](https://veroq.ai).

## Quick Start

```bash
pip install veroq
export VEROQ_API_KEY=vq_live_xxx
python agent.py
```

## Example Output

```
Checking earnings calendar...

Found 8 companies reporting:

  AAPL   | 2026-04-30 | EPS est: 1.96
  MSFT   | 2026-04-29 | EPS est: 3.22
  AMZN   | 2026-04-24 | EPS est: 1.40
  ...

Deep dive: AAPL
  Apple trades at $248.80 with RSI 37.94 (oversold)...

Pre-earnings signal: LEAN_BUY (63/100)
```

## Features

- Automatic earnings calendar scanning
- Pre-earnings analysis with trade signals
- EPS estimate tracking
- Deep-dive analysis on upcoming reporters
- Web search fallback for real-time coverage

## Links

- [VEROQ](https://veroq.ai) | [Python SDK](https://github.com/Veroq-api/veroq-python) | [Cookbook](https://github.com/Veroq-api/veroq-cookbook)