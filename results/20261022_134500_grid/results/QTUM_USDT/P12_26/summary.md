# EMA Hourly Continuation — QTUM/USDT P12_26

**Symbol:** QTUM/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 548 |
| net_profit_factor | 0.3491 |
| net_win_rate | 0.3942 |
| gross_profit_factor | 0.7746 |
| gross_win_rate | 0.4361 |
| sharpe_ratio | -10.1047 |
| sortino_ratio | -4.5697 |
| max_drawdown | 0.9542 |
| cagr | -0.8945 |
| net_avg_win | 23.6938 |
| net_avg_loss | -44.1519 |
| avg_hold_time_bars | 6.1916 |
| exposure | 0.2828 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
