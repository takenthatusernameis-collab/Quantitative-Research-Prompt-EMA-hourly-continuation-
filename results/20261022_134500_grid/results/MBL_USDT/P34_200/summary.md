# EMA Hourly Continuation — MBL/USDT P34_200

**Symbol:** MBL/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 280 |
| net_profit_factor | 0.3871 |
| net_win_rate | 0.3929 |
| gross_profit_factor | 0.6364 |
| gross_win_rate | 0.3964 |
| sharpe_ratio | -6.2341 |
| sortino_ratio | -1.9588 |
| max_drawdown | 0.7435 |
| cagr | -0.6245 |
| net_avg_win | 42.5649 |
| net_avg_loss | -71.1559 |
| avg_hold_time_bars | 22.5500 |
| exposure | 0.5219 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
