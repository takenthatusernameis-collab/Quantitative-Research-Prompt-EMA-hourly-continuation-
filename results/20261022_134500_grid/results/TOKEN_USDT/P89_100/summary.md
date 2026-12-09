# EMA Hourly Continuation — TOKEN/USDT P89_100

**Symbol:** TOKEN/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 346 |
| net_profit_factor | 0.2585 |
| net_win_rate | 0.3873 |
| gross_profit_factor | 0.7443 |
| gross_win_rate | 0.4306 |
| sharpe_ratio | -9.7671 |
| sortino_ratio | -3.5733 |
| max_drawdown | 0.9284 |
| cagr | -0.8533 |
| net_avg_win | 24.1388 |
| net_avg_loss | -59.0230 |
| avg_hold_time_bars | 2.1936 |
| exposure | 0.0633 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
