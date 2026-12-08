# EMA Hourly Continuation — WOD/USDT P89_100

**Symbol:** WOD/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 337 |
| net_profit_factor | 0.1442 |
| net_win_rate | 0.3442 |
| gross_profit_factor | 0.6186 |
| gross_win_rate | 0.3828 |
| sharpe_ratio | -10.2575 |
| sortino_ratio | -3.6697 |
| max_drawdown | 0.9361 |
| cagr | -0.8643 |
| net_avg_win | 13.5818 |
| net_avg_loss | -49.4443 |
| avg_hold_time_bars | 2.6202 |
| exposure | 0.0736 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
