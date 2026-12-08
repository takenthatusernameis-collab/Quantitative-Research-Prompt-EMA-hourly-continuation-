# EMA Hourly Continuation — ADX/USDT P55_144

**Symbol:** ADX/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 243 |
| net_profit_factor | 0.5529 |
| net_win_rate | 0.5021 |
| gross_profit_factor | 1.1054 |
| gross_win_rate | 0.5226 |
| sharpe_ratio | -3.8193 |
| sortino_ratio | -1.1136 |
| max_drawdown | 0.5609 |
| cagr | -0.4391 |
| net_avg_win | 55.4525 |
| net_avg_loss | -101.1236 |
| avg_hold_time_bars | 11.1399 |
| exposure | 0.2256 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
