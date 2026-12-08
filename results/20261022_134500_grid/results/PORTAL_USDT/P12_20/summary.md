# EMA Hourly Continuation — PORTAL/USDT P12_20

**Symbol:** PORTAL/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 859 |
| net_profit_factor | 0.2774 |
| net_win_rate | 0.3865 |
| gross_profit_factor | 0.6050 |
| gross_win_rate | 0.4168 |
| sharpe_ratio | -13.6420 |
| sortino_ratio | -7.6757 |
| max_drawdown | 0.9953 |
| cagr | -0.9797 |
| net_avg_win | 11.5048 |
| net_avg_loss | -26.1319 |
| avg_hold_time_bars | 2.3527 |
| exposure | 0.1684 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
