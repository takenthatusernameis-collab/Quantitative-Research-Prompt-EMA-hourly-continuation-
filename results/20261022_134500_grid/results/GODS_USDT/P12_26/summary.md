# EMA Hourly Continuation — GODS/USDT P12_26

**Symbol:** GODS/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 583 |
| net_profit_factor | 0.2732 |
| net_win_rate | 0.4202 |
| gross_profit_factor | 0.7441 |
| gross_win_rate | 0.4803 |
| sharpe_ratio | -10.3763 |
| sortino_ratio | -4.7773 |
| max_drawdown | 0.9676 |
| cagr | -0.9178 |
| net_avg_win | 14.8412 |
| net_avg_loss | -39.3787 |
| avg_hold_time_bars | 3.9811 |
| exposure | 0.1934 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
