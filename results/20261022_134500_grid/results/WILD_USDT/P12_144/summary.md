# EMA Hourly Continuation — WILD/USDT P12_144

**Symbol:** WILD/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 71 |
| net_profit_factor | 1.1700 |
| net_win_rate | 0.6197 |
| gross_profit_factor | 1.6395 |
| gross_win_rate | 0.6197 |
| sharpe_ratio | 0.5667 |
| sortino_ratio | 0.0930 |
| max_drawdown | 0.0591 |
| cagr | 0.0390 |
| net_avg_win | 84.2378 |
| net_avg_loss | -117.3278 |
| avg_hold_time_bars | 150.9577 |
| exposure | 0.8932 |

Decision label: exploratory signal


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
