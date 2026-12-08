# EMA Hourly Continuation — ORDER/USDT P34_55

**Symbol:** ORDER/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 447 |
| net_profit_factor | 0.4223 |
| net_win_rate | 0.4362 |
| gross_profit_factor | 0.7912 |
| gross_win_rate | 0.4452 |
| sharpe_ratio | -7.6587 |
| sortino_ratio | -3.0908 |
| max_drawdown | 0.8827 |
| cagr | -0.7864 |
| net_avg_win | 32.9655 |
| net_avg_loss | -60.4011 |
| avg_hold_time_bars | 3.9284 |
| exposure | 0.1463 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
