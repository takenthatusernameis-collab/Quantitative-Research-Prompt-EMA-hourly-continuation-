# EMA Hourly Continuation — SWELL/USDT P12_20

**Symbol:** SWELL/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 742 |
| net_profit_factor | 0.3692 |
| net_win_rate | 0.3814 |
| gross_profit_factor | 0.8217 |
| gross_win_rate | 0.4057 |
| sharpe_ratio | -12.5121 |
| sortino_ratio | -6.5516 |
| max_drawdown | 0.9887 |
| cagr | -0.9616 |
| net_avg_win | 20.4469 |
| net_avg_loss | -34.1424 |
| avg_hold_time_bars | 3.3612 |
| exposure | 0.2078 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
