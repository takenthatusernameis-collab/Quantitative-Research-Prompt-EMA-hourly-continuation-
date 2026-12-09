# EMA Hourly Continuation — OVR/USDT P12_50

**Symbol:** OVR/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 387 |
| net_profit_factor | 0.4013 |
| net_win_rate | 0.4160 |
| gross_profit_factor | 0.7395 |
| gross_win_rate | 0.4367 |
| sharpe_ratio | -7.1740 |
| sortino_ratio | -2.6947 |
| max_drawdown | 0.8447 |
| cagr | -0.7394 |
| net_avg_win | 35.0387 |
| net_avg_loss | -62.1963 |
| avg_hold_time_bars | 11.4651 |
| exposure | 0.3698 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
