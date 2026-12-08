# EMA Hourly Continuation — CHILLGUY/USDT P55_89

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 395 |
| net_profit_factor | 0.5409 |
| net_win_rate | 0.4633 |
| gross_profit_factor | 0.8858 |
| gross_win_rate | 0.4759 |
| sharpe_ratio | -4.9170 |
| sortino_ratio | -1.8851 |
| max_drawdown | 0.7092 |
| cagr | -0.5867 |
| net_avg_win | 45.1885 |
| net_avg_loss | -72.1156 |
| avg_hold_time_bars | 4.4380 |
| exposure | 0.1461 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
