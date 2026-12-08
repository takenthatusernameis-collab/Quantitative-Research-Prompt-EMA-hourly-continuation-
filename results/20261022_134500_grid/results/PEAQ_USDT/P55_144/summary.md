# EMA Hourly Continuation — PEAQ/USDT P55_144

**Symbol:** PEAQ/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 251 |
| net_profit_factor | 0.6515 |
| net_win_rate | 0.4741 |
| gross_profit_factor | 0.8949 |
| gross_win_rate | 0.4821 |
| sharpe_ratio | -2.6765 |
| sortino_ratio | -0.8159 |
| max_drawdown | 0.4389 |
| cagr | -0.3148 |
| net_avg_win | 63.5055 |
| net_avg_loss | -87.8745 |
| avg_hold_time_bars | 11.0478 |
| exposure | 0.2311 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
