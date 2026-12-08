# EMA Hourly Continuation — LYX/USDT P89_200

**Symbol:** LYX/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 248 |
| net_profit_factor | 0.5222 |
| net_win_rate | 0.4194 |
| gross_profit_factor | 0.7345 |
| gross_win_rate | 0.4315 |
| sharpe_ratio | -4.1501 |
| sortino_ratio | -1.2474 |
| max_drawdown | 0.5650 |
| cagr | -0.4435 |
| net_avg_win | 58.0012 |
| net_avg_loss | -80.2204 |
| avg_hold_time_bars | 10.5040 |
| exposure | 0.2171 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
