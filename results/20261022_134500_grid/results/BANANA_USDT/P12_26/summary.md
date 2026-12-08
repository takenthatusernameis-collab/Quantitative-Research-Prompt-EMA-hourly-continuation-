# EMA Hourly Continuation — BANANA/USDT P12_26

**Symbol:** BANANA/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 712 |
| net_profit_factor | 0.3696 |
| net_win_rate | 0.3989 |
| gross_profit_factor | 0.7999 |
| gross_win_rate | 0.4382 |
| sharpe_ratio | -11.6529 |
| sortino_ratio | -5.9760 |
| max_drawdown | 0.9844 |
| cagr | -0.9503 |
| net_avg_win | 20.3189 |
| net_avg_loss | -36.4765 |
| avg_hold_time_bars | 3.9649 |
| exposure | 0.2334 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
