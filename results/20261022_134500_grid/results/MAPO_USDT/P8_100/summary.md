# EMA Hourly Continuation — MAPO/USDT P8_100

**Symbol:** MAPO/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 266 |
| net_profit_factor | 0.3395 |
| net_win_rate | 0.3684 |
| gross_profit_factor | 0.7687 |
| gross_win_rate | 0.4060 |
| sharpe_ratio | -7.4392 |
| sortino_ratio | -2.3113 |
| max_drawdown | 0.8142 |
| cagr | -0.6983 |
| net_avg_win | 42.2922 |
| net_avg_loss | -72.6648 |
| avg_hold_time_bars | 33.2180 |
| exposure | 0.7363 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
