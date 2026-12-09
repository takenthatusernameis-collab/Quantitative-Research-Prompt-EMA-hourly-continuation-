# EMA Hourly Continuation — SD/USDT P55_100

**Symbol:** SD/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 351 |
| net_profit_factor | 0.3660 |
| net_win_rate | 0.3789 |
| gross_profit_factor | 0.6362 |
| gross_win_rate | 0.3875 |
| sharpe_ratio | -7.5139 |
| sortino_ratio | -2.6850 |
| max_drawdown | 0.8425 |
| cagr | -0.7291 |
| net_avg_win | 36.2621 |
| net_avg_loss | -60.4386 |
| avg_hold_time_bars | 7.1595 |
| exposure | 0.2077 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
