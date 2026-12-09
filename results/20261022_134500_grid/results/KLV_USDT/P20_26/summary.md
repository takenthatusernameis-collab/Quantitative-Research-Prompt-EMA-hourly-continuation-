# EMA Hourly Continuation — KLV/USDT P20_26

**Symbol:** KLV/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 633 |
| net_profit_factor | 0.1616 |
| net_win_rate | 0.2686 |
| gross_profit_factor | 0.5830 |
| gross_win_rate | 0.3270 |
| sharpe_ratio | -17.9942 |
| sortino_ratio | -9.3154 |
| max_drawdown | 0.9992 |
| cagr | -0.9947 |
| net_avg_win | 11.3281 |
| net_avg_loss | -25.7410 |
| avg_hold_time_bars | 2.6319 |
| exposure | 0.1388 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
