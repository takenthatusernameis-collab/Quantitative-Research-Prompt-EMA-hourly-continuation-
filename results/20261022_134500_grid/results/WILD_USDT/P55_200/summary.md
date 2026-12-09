# EMA Hourly Continuation — WILD/USDT P55_200

**Symbol:** WILD/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 221 |
| net_profit_factor | 0.7279 |
| net_win_rate | 0.4751 |
| gross_profit_factor | 0.9087 |
| gross_win_rate | 0.4751 |
| sharpe_ratio | -2.0051 |
| sortino_ratio | -0.5705 |
| max_drawdown | 0.3211 |
| cagr | -0.2337 |
| net_avg_win | 77.8556 |
| net_avg_loss | -96.8120 |
| avg_hold_time_bars | 22.1946 |
| exposure | 0.4088 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
