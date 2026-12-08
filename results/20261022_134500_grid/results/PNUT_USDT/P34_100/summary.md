# EMA Hourly Continuation — PNUT/USDT P34_100

**Symbol:** PNUT/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 369 |
| net_profit_factor | 0.5077 |
| net_win_rate | 0.4038 |
| gross_profit_factor | 0.7841 |
| gross_win_rate | 0.4201 |
| sharpe_ratio | -6.3330 |
| sortino_ratio | -2.3010 |
| max_drawdown | 0.7877 |
| cagr | -0.6745 |
| net_avg_win | 54.5156 |
| net_avg_loss | -72.7281 |
| avg_hold_time_bars | 10.4363 |
| exposure | 0.3183 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
