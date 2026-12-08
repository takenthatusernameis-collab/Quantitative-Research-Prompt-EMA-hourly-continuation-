# EMA Hourly Continuation — C98/USDT P8_100

**Symbol:** C98/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 345 |
| net_profit_factor | 0.5959 |
| net_win_rate | 0.4609 |
| gross_profit_factor | 0.8654 |
| gross_win_rate | 0.4696 |
| sharpe_ratio | -3.7777 |
| sortino_ratio | -1.3412 |
| max_drawdown | 0.5948 |
| cagr | -0.4683 |
| net_avg_win | 53.6989 |
| net_avg_loss | -77.0328 |
| avg_hold_time_bars | 24.0957 |
| exposure | 0.6927 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
