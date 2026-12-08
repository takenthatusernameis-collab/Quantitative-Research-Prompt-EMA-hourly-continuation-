# EMA Hourly Continuation — COOKIE/USDT P12_21

**Symbol:** COOKIE/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 786 |
| net_profit_factor | 0.3214 |
| net_win_rate | 0.3919 |
| gross_profit_factor | 0.6281 |
| gross_win_rate | 0.4173 |
| sharpe_ratio | -12.3468 |
| sortino_ratio | -6.6631 |
| max_drawdown | 0.9896 |
| cagr | -0.9639 |
| net_avg_win | 15.2139 |
| net_avg_loss | -30.5026 |
| avg_hold_time_bars | 2.6527 |
| exposure | 0.1737 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
