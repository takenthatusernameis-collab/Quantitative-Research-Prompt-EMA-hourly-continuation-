# EMA Hourly Continuation — ADX/USDT P21_26

**Symbol:** ADX/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 508 |
| net_profit_factor | 0.1945 |
| net_win_rate | 0.3228 |
| gross_profit_factor | 0.8269 |
| gross_win_rate | 0.4094 |
| sharpe_ratio | -14.9841 |
| sortino_ratio | -6.9225 |
| max_drawdown | 0.9954 |
| cagr | -0.9797 |
| net_avg_win | 14.6523 |
| net_avg_loss | -35.9159 |
| avg_hold_time_bars | 2.3189 |
| exposure | 0.0982 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
