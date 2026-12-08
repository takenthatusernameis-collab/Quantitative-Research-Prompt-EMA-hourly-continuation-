# EMA Hourly Continuation — GODS/USDT P8_50

**Symbol:** GODS/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 519 |
| net_profit_factor | 0.4957 |
| net_win_rate | 0.4855 |
| gross_profit_factor | 0.9344 |
| gross_win_rate | 0.5125 |
| sharpe_ratio | -5.2820 |
| sortino_ratio | -2.2809 |
| max_drawdown | 0.7961 |
| cagr | -0.6721 |
| net_avg_win | 30.5342 |
| net_avg_loss | -58.1400 |
| avg_hold_time_bars | 9.7341 |
| exposure | 0.4210 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
