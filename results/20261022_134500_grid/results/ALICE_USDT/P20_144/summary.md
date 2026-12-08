# EMA Hourly Continuation — ALICE/USDT P20_144

**Symbol:** ALICE/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 354 |
| net_profit_factor | 0.6293 |
| net_win_rate | 0.4689 |
| gross_profit_factor | 0.9191 |
| gross_win_rate | 0.4831 |
| sharpe_ratio | -3.5873 |
| sortino_ratio | -1.2886 |
| max_drawdown | 0.5736 |
| cagr | -0.4547 |
| net_avg_win | 57.7070 |
| net_avg_loss | -80.9674 |
| avg_hold_time_bars | 16.0339 |
| exposure | 0.4730 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
