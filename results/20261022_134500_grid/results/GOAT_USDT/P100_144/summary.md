# EMA Hourly Continuation — GOAT/USDT P100_144

**Symbol:** GOAT/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 292 |
| net_profit_factor | 0.3870 |
| net_win_rate | 0.4075 |
| gross_profit_factor | 0.7239 |
| gross_win_rate | 0.4178 |
| sharpe_ratio | -6.6692 |
| sortino_ratio | -2.1581 |
| max_drawdown | 0.7837 |
| cagr | -0.6634 |
| net_avg_win | 41.2641 |
| net_avg_loss | -73.3365 |
| avg_hold_time_bars | 4.7192 |
| exposure | 0.1139 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
