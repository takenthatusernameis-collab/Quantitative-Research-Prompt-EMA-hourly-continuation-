# EMA Hourly Continuation — GIGA/USDT P12_26

**Symbol:** GIGA/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 792 |
| net_profit_factor | 0.4809 |
| net_win_rate | 0.4040 |
| gross_profit_factor | 0.8602 |
| gross_win_rate | 0.4217 |
| sharpe_ratio | -10.4160 |
| sortino_ratio | -5.6394 |
| max_drawdown | 0.9760 |
| cagr | -0.9320 |
| net_avg_win | 28.2468 |
| net_avg_loss | -39.8199 |
| avg_hold_time_bars | 3.3687 |
| exposure | 0.2205 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
