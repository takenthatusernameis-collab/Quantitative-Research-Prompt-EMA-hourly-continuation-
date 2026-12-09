# EMA Hourly Continuation — OVR/USDT P55_100

**Symbol:** OVR/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 213 |
| net_profit_factor | 0.4372 |
| net_win_rate | 0.4507 |
| gross_profit_factor | 0.9162 |
| gross_win_rate | 0.4883 |
| sharpe_ratio | -4.7931 |
| sortino_ratio | -1.3486 |
| max_drawdown | 0.5962 |
| cagr | -0.4814 |
| net_avg_win | 47.9972 |
| net_avg_loss | -90.0825 |
| avg_hold_time_bars | 6.7277 |
| exposure | 0.1194 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
