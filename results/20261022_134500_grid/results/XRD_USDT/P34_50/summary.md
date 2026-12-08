# EMA Hourly Continuation — XRD/USDT P34_50

**Symbol:** XRD/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 439 |
| net_profit_factor | 0.2398 |
| net_win_rate | 0.3280 |
| gross_profit_factor | 0.5255 |
| gross_win_rate | 0.3508 |
| sharpe_ratio | -10.8889 |
| sortino_ratio | -4.4201 |
| max_drawdown | 0.9550 |
| cagr | -0.8934 |
| net_avg_win | 20.8841 |
| net_avg_loss | -42.5131 |
| avg_hold_time_bars | 4.7198 |
| exposure | 0.1727 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
