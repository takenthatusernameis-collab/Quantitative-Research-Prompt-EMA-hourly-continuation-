# EMA Hourly Continuation — SYRUP/USDT P89_200

**Symbol:** SYRUP/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 194 |
| net_profit_factor | 0.7014 |
| net_win_rate | 0.5155 |
| gross_profit_factor | 1.0666 |
| gross_win_rate | 0.5206 |
| sharpe_ratio | -1.9437 |
| sortino_ratio | -0.5090 |
| max_drawdown | 0.3293 |
| cagr | -0.2209 |
| net_avg_win | 68.4967 |
| net_avg_loss | -103.8939 |
| avg_hold_time_bars | 11.7474 |
| exposure | 0.1884 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
