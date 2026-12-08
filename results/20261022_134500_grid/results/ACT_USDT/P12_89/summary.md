# EMA Hourly Continuation — ACT/USDT P12_89

**Symbol:** ACT/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 297 |
| net_profit_factor | 0.6458 |
| net_win_rate | 0.4545 |
| gross_profit_factor | 0.8393 |
| gross_win_rate | 0.4545 |
| sharpe_ratio | -3.2238 |
| sortino_ratio | -1.0602 |
| max_drawdown | 0.5090 |
| cagr | -0.3923 |
| net_avg_win | 66.7862 |
| net_avg_loss | -86.1777 |
| avg_hold_time_bars | 23.8418 |
| exposure | 0.5901 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
