# EMA Hourly Continuation — ALEPH/USDT P100_144

**Symbol:** ALEPH/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 262 |
| net_profit_factor | 0.3374 |
| net_win_rate | 0.4008 |
| gross_profit_factor | 0.6994 |
| gross_win_rate | 0.4122 |
| sharpe_ratio | -6.8099 |
| sortino_ratio | -2.1064 |
| max_drawdown | 0.7664 |
| cagr | -0.6534 |
| net_avg_win | 37.1405 |
| net_avg_loss | -73.6156 |
| avg_hold_time_bars | 5.8130 |
| exposure | 0.1269 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
