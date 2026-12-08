# EMA Hourly Continuation — PNUT/USDT P89_200

**Symbol:** PNUT/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 246 |
| net_profit_factor | 0.4548 |
| net_win_rate | 0.3984 |
| gross_profit_factor | 0.7075 |
| gross_win_rate | 0.4065 |
| sharpe_ratio | -5.2985 |
| sortino_ratio | -1.5728 |
| max_drawdown | 0.6699 |
| cagr | -0.5350 |
| net_avg_win | 55.5455 |
| net_avg_loss | -80.8772 |
| avg_hold_time_bars | 11.3537 |
| exposure | 0.2308 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
