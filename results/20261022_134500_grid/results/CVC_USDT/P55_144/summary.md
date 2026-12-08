# EMA Hourly Continuation — CVC/USDT P55_144

**Symbol:** CVC/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 233 |
| net_profit_factor | 0.6417 |
| net_win_rate | 0.5107 |
| gross_profit_factor | 1.0421 |
| gross_win_rate | 0.5150 |
| sharpe_ratio | -2.7724 |
| sortino_ratio | -0.8108 |
| max_drawdown | 0.4288 |
| cagr | -0.3216 |
| net_avg_win | 62.0468 |
| net_avg_loss | -100.9277 |
| avg_hold_time_bars | 13.6481 |
| exposure | 0.2650 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
