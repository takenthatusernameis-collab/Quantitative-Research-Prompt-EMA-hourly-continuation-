# EMA Hourly Continuation — CHILLGUY/USDT P34_50

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 497 |
| net_profit_factor | 0.4037 |
| net_win_rate | 0.4205 |
| gross_profit_factor | 0.7561 |
| gross_win_rate | 0.4386 |
| sharpe_ratio | -8.2730 |
| sortino_ratio | -3.5407 |
| max_drawdown | 0.9106 |
| cagr | -0.8248 |
| net_avg_win | 29.4102 |
| net_avg_loss | -52.8696 |
| avg_hold_time_bars | 3.1107 |
| exposure | 0.1288 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
