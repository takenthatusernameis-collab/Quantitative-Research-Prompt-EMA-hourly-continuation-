# EMA Hourly Continuation — KRL/USDT P12_55

**Symbol:** KRL/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 270 |
| net_profit_factor | 0.3165 |
| net_win_rate | 0.4185 |
| gross_profit_factor | 1.0217 |
| gross_win_rate | 0.4963 |
| sharpe_ratio | -7.9070 |
| sortino_ratio | -2.5115 |
| max_drawdown | 0.8593 |
| cagr | -0.7475 |
| net_avg_win | 34.7500 |
| net_avg_loss | -79.0359 |
| avg_hold_time_bars | 20.3926 |
| exposure | 0.4588 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
