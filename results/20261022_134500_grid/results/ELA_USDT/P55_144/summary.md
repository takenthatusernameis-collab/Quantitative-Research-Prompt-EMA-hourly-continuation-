# EMA Hourly Continuation — ELA/USDT P55_144

**Symbol:** ELA/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 312 |
| net_profit_factor | 0.4846 |
| net_win_rate | 0.4231 |
| gross_profit_factor | 0.7740 |
| gross_win_rate | 0.4391 |
| sharpe_ratio | -5.1334 |
| sortino_ratio | -1.7246 |
| max_drawdown | 0.6813 |
| cagr | -0.5614 |
| net_avg_win | 48.1963 |
| net_avg_loss | -72.9359 |
| avg_hold_time_bars | 11.6154 |
| exposure | 0.3020 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
