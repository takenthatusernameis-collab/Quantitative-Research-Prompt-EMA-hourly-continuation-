# EMA Hourly Continuation — CAT/USDT P12_20

**Symbol:** CAT/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 808 |
| net_profit_factor | 0.3326 |
| net_win_rate | 0.3824 |
| gross_profit_factor | 0.7758 |
| gross_win_rate | 0.4121 |
| sharpe_ratio | -13.9226 |
| sortino_ratio | -7.6846 |
| max_drawdown | 0.9952 |
| cagr | -0.9798 |
| net_avg_win | 16.0530 |
| net_avg_loss | -29.8848 |
| avg_hold_time_bars | 2.5198 |
| exposure | 0.1697 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
