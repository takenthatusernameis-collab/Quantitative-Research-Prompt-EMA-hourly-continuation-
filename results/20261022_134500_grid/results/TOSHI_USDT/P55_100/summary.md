# EMA Hourly Continuation — TOSHI/USDT P55_100

**Symbol:** TOSHI/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 382 |
| net_profit_factor | 0.5169 |
| net_win_rate | 0.4450 |
| gross_profit_factor | 0.9248 |
| gross_win_rate | 0.4581 |
| sharpe_ratio | -6.5125 |
| sortino_ratio | -2.4167 |
| max_drawdown | 0.8113 |
| cagr | -0.6966 |
| net_avg_win | 50.8196 |
| net_avg_loss | -78.8353 |
| avg_hold_time_bars | 4.8796 |
| exposure | 0.1541 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
