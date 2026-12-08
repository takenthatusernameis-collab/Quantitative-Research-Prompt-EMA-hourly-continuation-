# EMA Hourly Continuation — COOKIE/USDT P21_55

**Symbol:** COOKIE/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 525 |
| net_profit_factor | 0.4155 |
| net_win_rate | 0.4210 |
| gross_profit_factor | 0.7458 |
| gross_win_rate | 0.4343 |
| sharpe_ratio | -8.1513 |
| sortino_ratio | -3.5368 |
| max_drawdown | 0.9135 |
| cagr | -0.8283 |
| net_avg_win | 29.2871 |
| net_avg_loss | -51.2417 |
| avg_hold_time_bars | 5.5810 |
| exposure | 0.2442 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
