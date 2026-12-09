# EMA Hourly Continuation — SPA/USDT P55_144

**Symbol:** SPA/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 304 |
| net_profit_factor | 0.4310 |
| net_win_rate | 0.4309 |
| gross_profit_factor | 0.7545 |
| gross_win_rate | 0.4441 |
| sharpe_ratio | -5.4059 |
| sortino_ratio | -1.7999 |
| max_drawdown | 0.7093 |
| cagr | -0.5776 |
| net_avg_win | 40.0634 |
| net_avg_loss | -70.3868 |
| avg_hold_time_bars | 10.9704 |
| exposure | 0.2779 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
