# EMA Hourly Continuation — SUPRA/USDT P55_200

**Symbol:** SUPRA/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 298 |
| net_profit_factor | 0.6325 |
| net_win_rate | 0.4362 |
| gross_profit_factor | 0.8408 |
| gross_win_rate | 0.4396 |
| sharpe_ratio | -3.7728 |
| sortino_ratio | -1.2370 |
| max_drawdown | 0.5901 |
| cagr | -0.4426 |
| net_avg_win | 72.9456 |
| net_avg_loss | -89.2407 |
| avg_hold_time_bars | 14.2517 |
| exposure | 0.3539 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
