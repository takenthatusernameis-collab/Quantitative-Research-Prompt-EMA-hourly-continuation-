# EMA Hourly Continuation — BRISE/USDT P55_200

**Symbol:** BRISE/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 331 |
| net_profit_factor | 0.2978 |
| net_win_rate | 0.2900 |
| gross_profit_factor | 0.4224 |
| gross_win_rate | 0.2900 |
| sharpe_ratio | -8.9123 |
| sortino_ratio | -3.1177 |
| max_drawdown | 0.8707 |
| cagr | -0.7715 |
| net_avg_win | 38.3234 |
| net_avg_loss | -52.5750 |
| avg_hold_time_bars | 11.9245 |
| exposure | 0.3289 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
