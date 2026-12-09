# EMA Hourly Continuation — OVR/USDT P20_144

**Symbol:** OVR/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 200 |
| net_profit_factor | 0.4727 |
| net_win_rate | 0.4350 |
| gross_profit_factor | 0.7573 |
| gross_win_rate | 0.4400 |
| sharpe_ratio | -4.2569 |
| sortino_ratio | -1.1350 |
| max_drawdown | 0.5682 |
| cagr | -0.4375 |
| net_avg_win | 56.1839 |
| net_avg_loss | -91.5083 |
| avg_hold_time_bars | 29.7500 |
| exposure | 0.4958 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
