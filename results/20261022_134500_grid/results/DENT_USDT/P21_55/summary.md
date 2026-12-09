# EMA Hourly Continuation — DENT/USDT P21_55

**Symbol:** DENT/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 714 |
| net_profit_factor | 0.3725 |
| net_win_rate | 0.3403 |
| gross_profit_factor | 0.6535 |
| gross_win_rate | 0.3473 |
| sharpe_ratio | -12.1275 |
| sortino_ratio | -6.1696 |
| max_drawdown | 0.9846 |
| cagr | -0.9518 |
| net_avg_win | 24.0438 |
| net_avg_loss | -33.3030 |
| avg_hold_time_bars | 4.4860 |
| exposure | 0.2669 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
