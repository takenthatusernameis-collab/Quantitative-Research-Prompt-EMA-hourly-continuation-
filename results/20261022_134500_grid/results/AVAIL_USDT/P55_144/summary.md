# EMA Hourly Continuation — AVAIL/USDT P55_144

**Symbol:** AVAIL/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 259 |
| net_profit_factor | 0.4185 |
| net_win_rate | 0.4208 |
| gross_profit_factor | 0.6889 |
| gross_win_rate | 0.4247 |
| sharpe_ratio | -4.9980 |
| sortino_ratio | -1.5212 |
| max_drawdown | 0.6609 |
| cagr | -0.5243 |
| net_avg_win | 42.1649 |
| net_avg_loss | -73.2089 |
| avg_hold_time_bars | 14.2857 |
| exposure | 0.3083 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
