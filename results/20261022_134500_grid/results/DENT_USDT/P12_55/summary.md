# EMA Hourly Continuation — DENT/USDT P12_55

**Symbol:** DENT/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 788 |
| net_profit_factor | 0.3818 |
| net_win_rate | 0.3376 |
| gross_profit_factor | 0.6028 |
| gross_win_rate | 0.3426 |
| sharpe_ratio | -12.3167 |
| sortino_ratio | -6.5609 |
| max_drawdown | 0.9879 |
| cagr | -0.9598 |
| net_avg_win | 22.9370 |
| net_avg_loss | -30.6108 |
| avg_hold_time_bars | 5.8629 |
| exposure | 0.3850 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
