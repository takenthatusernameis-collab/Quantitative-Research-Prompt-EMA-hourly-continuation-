# EMA Hourly Continuation — LRC/USDT P50_100

**Symbol:** LRC/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 445 |
| net_profit_factor | 0.4142 |
| net_win_rate | 0.3978 |
| gross_profit_factor | 0.7599 |
| gross_win_rate | 0.4112 |
| sharpe_ratio | -8.0208 |
| sortino_ratio | -3.2341 |
| max_drawdown | 0.8860 |
| cagr | -0.7939 |
| net_avg_win | 35.3494 |
| net_avg_loss | -56.3703 |
| avg_hold_time_bars | 5.4090 |
| exposure | 0.2006 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
