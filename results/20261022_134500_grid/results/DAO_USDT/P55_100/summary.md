# EMA Hourly Continuation — DAO/USDT P55_100

**Symbol:** DAO/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 524 |
| net_profit_factor | 0.1432 |
| net_win_rate | 0.2405 |
| gross_profit_factor | 0.3101 |
| gross_win_rate | 0.2672 |
| sharpe_ratio | -14.6900 |
| sortino_ratio | -6.6274 |
| max_drawdown | 0.9890 |
| cagr | -0.9626 |
| net_avg_win | 13.1169 |
| net_avg_loss | -28.9995 |
| avg_hold_time_bars | 4.4676 |
| exposure | 0.1951 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
