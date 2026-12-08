# EMA Hourly Continuation — COW/USDT P20_34

**Symbol:** COW/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 547 |
| net_profit_factor | 0.3266 |
| net_win_rate | 0.4278 |
| gross_profit_factor | 0.7632 |
| gross_win_rate | 0.4717 |
| sharpe_ratio | -8.8693 |
| sortino_ratio | -3.9818 |
| max_drawdown | 0.9337 |
| cagr | -0.8576 |
| net_avg_win | 19.3223 |
| net_avg_loss | -44.2282 |
| avg_hold_time_bars | 4.3419 |
| exposure | 0.1963 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
