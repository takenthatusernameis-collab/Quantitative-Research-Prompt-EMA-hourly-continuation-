# EMA Hourly Continuation — ACS/USDT P26_50

**Symbol:** ACS/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 632 |
| net_profit_factor | 0.2447 |
| net_win_rate | 0.3165 |
| gross_profit_factor | 0.5429 |
| gross_win_rate | 0.3402 |
| sharpe_ratio | -14.1229 |
| sortino_ratio | -6.8319 |
| max_drawdown | 0.9926 |
| cagr | -0.9705 |
| net_avg_win | 16.0736 |
| net_avg_loss | -30.4112 |
| avg_hold_time_bars | 5.3513 |
| exposure | 0.2795 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
