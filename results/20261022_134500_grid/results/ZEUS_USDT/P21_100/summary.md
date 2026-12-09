# EMA Hourly Continuation — ZEUS/USDT P21_100

**Symbol:** ZEUS/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 584 |
| net_profit_factor | 0.5452 |
| net_win_rate | 0.3784 |
| gross_profit_factor | 0.7648 |
| gross_win_rate | 0.3836 |
| sharpe_ratio | -8.2568 |
| sortino_ratio | -3.7903 |
| max_drawdown | 0.9211 |
| cagr | -0.8366 |
| net_avg_win | 49.7143 |
| net_avg_loss | -55.5111 |
| avg_hold_time_bars | 7.8716 |
| exposure | 0.3831 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
