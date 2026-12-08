# EMA Hourly Continuation — XAVA/USDT P8_200

**Symbol:** XAVA/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 136 |
| net_profit_factor | 0.7757 |
| net_win_rate | 0.5368 |
| gross_profit_factor | 1.1586 |
| gross_win_rate | 0.5441 |
| sharpe_ratio | -1.1257 |
| sortino_ratio | -0.2458 |
| max_drawdown | 0.2406 |
| cagr | -0.1172 |
| net_avg_win | 74.3896 |
| net_avg_loss | -111.1222 |
| avg_hold_time_bars | 73.0074 |
| exposure | 0.8274 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
