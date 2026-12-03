# EMA Hourly Continuation — ESE/USDT P144_200

**Symbol:** ESE/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 354 |
| net_profit_factor | 0.5022 |
| net_win_rate | 0.4548 |
| gross_profit_factor | 0.8283 |
| gross_win_rate | 0.4605 |
| sharpe_ratio | -3.7502 |
| sortino_ratio | -0.9896 |
| max_drawdown | 0.7209 |
| cagr | -0.3827 |
| net_avg_win | 44.0124 |
| net_avg_loss | -73.1014 |
| avg_hold_time_bars | 7.1751 |
| exposure | 0.1155 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
