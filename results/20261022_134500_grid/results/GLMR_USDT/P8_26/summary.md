# EMA Hourly Continuation — GLMR/USDT P8_26

**Symbol:** GLMR/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 904 |
| net_profit_factor | 0.3552 |
| net_win_rate | 0.3905 |
| gross_profit_factor | 0.7783 |
| gross_win_rate | 0.4137 |
| sharpe_ratio | -12.5500 |
| sortino_ratio | -7.2035 |
| max_drawdown | 0.9934 |
| cagr | -0.9725 |
| net_avg_win | 15.4907 |
| net_avg_loss | -27.9407 |
| avg_hold_time_bars | 3.9923 |
| exposure | 0.3008 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
