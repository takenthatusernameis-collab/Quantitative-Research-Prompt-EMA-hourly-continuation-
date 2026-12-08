# EMA Hourly Continuation — GODS/USDT P26_34

**Symbol:** GODS/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 447 |
| net_profit_factor | 0.2235 |
| net_win_rate | 0.3691 |
| gross_profit_factor | 0.7859 |
| gross_win_rate | 0.4609 |
| sharpe_ratio | -11.2138 |
| sortino_ratio | -4.6327 |
| max_drawdown | 0.9664 |
| cagr | -0.9156 |
| net_avg_win | 16.8540 |
| net_avg_loss | -44.1228 |
| avg_hold_time_bars | 3.4609 |
| exposure | 0.1289 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
