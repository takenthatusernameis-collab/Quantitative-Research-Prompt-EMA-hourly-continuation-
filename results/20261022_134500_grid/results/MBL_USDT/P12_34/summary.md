# EMA Hourly Continuation — MBL/USDT P12_34

**Symbol:** MBL/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 748 |
| net_profit_factor | 0.1998 |
| net_win_rate | 0.3342 |
| gross_profit_factor | 0.5431 |
| gross_win_rate | 0.3556 |
| sharpe_ratio | -15.3166 |
| sortino_ratio | -8.1625 |
| max_drawdown | 0.9970 |
| cagr | -0.9849 |
| net_avg_win | 9.9589 |
| net_avg_loss | -25.0183 |
| avg_hold_time_bars | 5.2941 |
| exposure | 0.3273 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
