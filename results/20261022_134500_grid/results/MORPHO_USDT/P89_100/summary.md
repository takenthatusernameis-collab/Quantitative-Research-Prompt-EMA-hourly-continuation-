# EMA Hourly Continuation — MORPHO/USDT P89_100

**Symbol:** MORPHO/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 358 |
| net_profit_factor | 0.2258 |
| net_win_rate | 0.3687 |
| gross_profit_factor | 0.6489 |
| gross_win_rate | 0.4022 |
| sharpe_ratio | -10.5531 |
| sortino_ratio | -3.9396 |
| max_drawdown | 0.9468 |
| cagr | -0.8826 |
| net_avg_win | 20.9203 |
| net_avg_loss | -54.1128 |
| avg_hold_time_bars | 2.6676 |
| exposure | 0.0796 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
