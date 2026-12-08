# EMA Hourly Continuation — ADX/USDT P34_50

**Symbol:** ADX/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 398 |
| net_profit_factor | 0.2973 |
| net_win_rate | 0.4322 |
| gross_profit_factor | 1.0145 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -9.0606 |
| sortino_ratio | -3.5376 |
| max_drawdown | 0.9167 |
| cagr | -0.8336 |
| net_avg_win | 22.4870 |
| net_avg_loss | -57.5672 |
| avg_hold_time_bars | 3.5779 |
| exposure | 0.1187 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
