# EMA Hourly Continuation — NATIX/USDT P89_100

**Symbol:** NATIX/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 309 |
| net_profit_factor | 0.1867 |
| net_win_rate | 0.3172 |
| gross_profit_factor | 0.4952 |
| gross_win_rate | 0.3301 |
| sharpe_ratio | -10.0045 |
| sortino_ratio | -3.4249 |
| max_drawdown | 0.9140 |
| cagr | -0.8332 |
| net_avg_win | 21.4093 |
| net_avg_loss | -53.2604 |
| avg_hold_time_bars | 3.8511 |
| exposure | 0.0992 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
