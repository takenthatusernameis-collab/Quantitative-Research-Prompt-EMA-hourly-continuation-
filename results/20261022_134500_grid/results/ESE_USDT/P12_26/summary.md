# EMA Hourly Continuation — ESE/USDT P12_26

**Symbol:** ESE/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1211 |
| net_profit_factor | 0.3927 |
| net_win_rate | 0.4154 |
| gross_profit_factor | 0.8094 |
| gross_win_rate | 0.4277 |
| sharpe_ratio | -10.9463 |
| sortino_ratio | -5.3323 |
| max_drawdown | 0.9992 |
| cagr | -0.9404 |
| net_avg_win | 12.8468 |
| net_avg_loss | -23.2395 |
| avg_hold_time_bars | 4.4946 |
| exposure | 0.2474 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
