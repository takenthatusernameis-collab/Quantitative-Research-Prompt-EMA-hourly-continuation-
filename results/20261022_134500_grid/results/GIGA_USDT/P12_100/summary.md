# EMA Hourly Continuation — GIGA/USDT P12_100

**Symbol:** GIGA/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 430 |
| net_profit_factor | 0.6353 |
| net_win_rate | 0.4419 |
| gross_profit_factor | 0.8683 |
| gross_win_rate | 0.4488 |
| sharpe_ratio | -4.6822 |
| sortino_ratio | -1.8508 |
| max_drawdown | 0.7081 |
| cagr | -0.5788 |
| net_avg_win | 63.9024 |
| net_avg_loss | -79.6308 |
| avg_hold_time_bars | 15.0047 |
| exposure | 0.5333 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
