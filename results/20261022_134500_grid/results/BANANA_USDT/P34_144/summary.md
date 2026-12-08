# EMA Hourly Continuation — BANANA/USDT P34_144

**Symbol:** BANANA/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 256 |
| net_profit_factor | 0.5867 |
| net_win_rate | 0.4727 |
| gross_profit_factor | 0.9389 |
| gross_win_rate | 0.4844 |
| sharpe_ratio | -3.4497 |
| sortino_ratio | -1.0351 |
| max_drawdown | 0.5400 |
| cagr | -0.3991 |
| net_avg_win | 59.2426 |
| net_avg_loss | -90.5070 |
| avg_hold_time_bars | 21.2969 |
| exposure | 0.4507 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
