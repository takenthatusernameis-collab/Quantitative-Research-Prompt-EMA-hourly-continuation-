# EMA Hourly Continuation — TOSHI/USDT P12_144

**Symbol:** TOSHI/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 279 |
| net_profit_factor | 0.6035 |
| net_win_rate | 0.4552 |
| gross_profit_factor | 0.8721 |
| gross_win_rate | 0.4659 |
| sharpe_ratio | -3.5282 |
| sortino_ratio | -1.1226 |
| max_drawdown | 0.5414 |
| cagr | -0.4091 |
| net_avg_win | 61.8826 |
| net_avg_loss | -85.6787 |
| avg_hold_time_bars | 28.8029 |
| exposure | 0.6642 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
