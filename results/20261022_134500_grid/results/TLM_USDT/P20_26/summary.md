# EMA Hourly Continuation — TLM/USDT P20_26

**Symbol:** TLM/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 643 |
| net_profit_factor | 0.2154 |
| net_win_rate | 0.3328 |
| gross_profit_factor | 0.5566 |
| gross_win_rate | 0.3997 |
| sharpe_ratio | -14.3333 |
| sortino_ratio | -7.0695 |
| max_drawdown | 0.9943 |
| cagr | -0.9754 |
| net_avg_win | 12.7538 |
| net_avg_loss | -29.5325 |
| avg_hold_time_bars | 2.4712 |
| exposure | 0.1313 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
