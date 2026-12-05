# MT5 Backtest Review Demo

Different backtest builds, strategy settings, or tick models can make two reports incomparable even when they cover the same symbol and dates. This small Python tool compares the recorded inputs for two MetaTrader 5 runs and flags differences before their results are compared.

The demo is inspired by a workflow I use to record the EA build, strategy settings, and original results for MT5 research. Both examples here are synthetic. They contain fictitious build IDs and no strategy code, account information, or live trading data.

## Run the demo

Requires Python 3.10 or later. No dependencies.

```sh
python3 review.py examples/baseline.json examples/candidate.json
```

The sample runs cover the same XAUUSD period. The candidate changes the EA build, settings, and tick model. The output points to each changed field.

```text
DIFFERENT ea_build: 'demo-build-01' -> 'demo-build-02'
DIFFERENT settings_id: 'demo-settings-01' -> 'demo-settings-02'
DIFFERENT tick_model: 'every tick based on real ticks' -> '1 minute OHLC'
```

Compare the baseline with itself to see the matching case. Exit codes are 0 for matching fields, 1 for differences, and 2 for invalid input. A match only covers the listed fields. The checker does not authenticate the source reports or verify strategy correctness.

## What I would build with Grok Build

I would extend this demo to review the Strategy Tester report, run manifest, and settings together. I'd give Grok Build synthetic cases with known discrepancies and measure whether it flags the correct issue, cites the supporting file, and avoids false positives on matching runs. The deterministic comparison would stay available as a baseline. I'd share minimal reproductions of any missed discrepancies or unsupported conclusions with the Grok team.
