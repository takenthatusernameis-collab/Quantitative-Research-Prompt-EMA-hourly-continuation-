# EMA Hourly Continuation — ESE/USDT P8_34

**Symbol:** ESE/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1226 |
| net_profit_factor | 0.4847 |
| net_win_rate | 0.4315 |
| gross_profit_factor | 0.8448 |
| gross_win_rate | 0.4486 |
| sharpe_ratio | -8.9626 |
| sortino_ratio | -4.3569 |
| max_drawdown | 0.9968 |
| cagr | -0.8949 |
| net_avg_win | 17.7205 |
| net_avg_loss | -27.7464 |
| avg_hold_time_bars | 6.7610 |
| exposure | 0.3768 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
