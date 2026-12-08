# EMA Hourly Continuation — SUPRA/USDT P12_200

**Symbol:** SUPRA/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 373 |
| net_profit_factor | 0.6260 |
| net_win_rate | 0.4477 |
| gross_profit_factor | 0.8221 |
| gross_win_rate | 0.4504 |
| sharpe_ratio | -3.8601 |
| sortino_ratio | -1.4110 |
| max_drawdown | 0.6124 |
| cagr | -0.4917 |
| net_avg_win | 60.5471 |
| net_avg_loss | -78.4133 |
| avg_hold_time_bars | 20.3485 |
| exposure | 0.6325 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
