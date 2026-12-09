# EMA Hourly Continuation — KLV/USDT P50_144

**Symbol:** KLV/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 200 |
| net_profit_factor | 0.4202 |
| net_win_rate | 0.4000 |
| gross_profit_factor | 0.7306 |
| gross_win_rate | 0.4150 |
| sharpe_ratio | -5.0097 |
| sortino_ratio | -1.3356 |
| max_drawdown | 0.6380 |
| cagr | -0.4910 |
| net_avg_win | 54.6669 |
| net_avg_loss | -86.7323 |
| avg_hold_time_bars | 23.0400 |
| exposure | 0.3840 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
