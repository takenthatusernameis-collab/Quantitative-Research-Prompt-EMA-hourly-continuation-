# EMA Hourly Continuation — ALEPH/USDT P12_100

**Symbol:** ALEPH/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 390 |
| net_profit_factor | 0.4952 |
| net_win_rate | 0.4410 |
| gross_profit_factor | 0.7860 |
| gross_win_rate | 0.4538 |
| sharpe_ratio | -5.4458 |
| sortino_ratio | -2.0253 |
| max_drawdown | 0.7490 |
| cagr | -0.6286 |
| net_avg_win | 42.3455 |
| net_avg_loss | -67.4676 |
| avg_hold_time_bars | 12.8128 |
| exposure | 0.4164 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
