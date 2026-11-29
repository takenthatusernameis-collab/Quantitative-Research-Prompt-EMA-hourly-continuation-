# EMA Hourly Continuation — HEART/USDT P26_100

**Symbol:** HEART/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 522 |
| net_profit_factor | 0.5301 |
| net_win_rate | 0.4483 |
| gross_profit_factor | 0.7816 |
| gross_win_rate | 0.4521 |
| sharpe_ratio | -4.1480 |
| sortino_ratio | -1.3169 |
| max_drawdown | 0.8175 |
| cagr | -0.4784 |
| net_avg_win | 38.8125 |
| net_avg_loss | -59.4837 |
| avg_hold_time_bars | 13.5460 |
| exposure | 0.3214 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
