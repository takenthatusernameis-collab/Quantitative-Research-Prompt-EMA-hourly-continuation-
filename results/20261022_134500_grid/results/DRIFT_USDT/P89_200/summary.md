# EMA Hourly Continuation — DRIFT/USDT P89_200

**Symbol:** DRIFT/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 189 |
| net_profit_factor | 0.6404 |
| net_win_rate | 0.4815 |
| gross_profit_factor | 0.9215 |
| gross_win_rate | 0.4815 |
| sharpe_ratio | -2.4885 |
| sortino_ratio | -0.6523 |
| max_drawdown | 0.3750 |
| cagr | -0.2676 |
| net_avg_win | 67.9409 |
| net_avg_loss | -98.5167 |
| avg_hold_time_bars | 16.1058 |
| exposure | 0.2537 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
