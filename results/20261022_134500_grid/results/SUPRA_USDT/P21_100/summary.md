# EMA Hourly Continuation — SUPRA/USDT P21_100

**Symbol:** SUPRA/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 531 |
| net_profit_factor | 0.5703 |
| net_win_rate | 0.4237 |
| gross_profit_factor | 0.7708 |
| gross_win_rate | 0.4237 |
| sharpe_ratio | -6.0185 |
| sortino_ratio | -2.6402 |
| max_drawdown | 0.8293 |
| cagr | -0.7133 |
| net_avg_win | 48.3283 |
| net_avg_loss | -62.3107 |
| avg_hold_time_bars | 7.5725 |
| exposure | 0.3351 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
