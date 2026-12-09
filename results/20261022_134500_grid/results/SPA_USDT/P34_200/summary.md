# EMA Hourly Continuation — SPA/USDT P34_200

**Symbol:** SPA/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 237 |
| net_profit_factor | 0.5113 |
| net_win_rate | 0.4346 |
| gross_profit_factor | 0.8030 |
| gross_win_rate | 0.4346 |
| sharpe_ratio | -4.4864 |
| sortino_ratio | -1.3186 |
| max_drawdown | 0.6025 |
| cagr | -0.4667 |
| net_avg_win | 58.6410 |
| net_avg_loss | -88.1574 |
| avg_hold_time_bars | 26.7300 |
| exposure | 0.5279 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
