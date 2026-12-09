# EMA Hourly Continuation — SD/USDT P12_200

**Symbol:** SD/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 306 |
| net_profit_factor | 0.5657 |
| net_win_rate | 0.4444 |
| gross_profit_factor | 0.7789 |
| gross_win_rate | 0.4477 |
| sharpe_ratio | -3.8827 |
| sortino_ratio | -1.2854 |
| max_drawdown | 0.5945 |
| cagr | -0.4553 |
| net_avg_win | 54.3827 |
| net_avg_loss | -76.9077 |
| avg_hold_time_bars | 25.1078 |
| exposure | 0.6351 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
