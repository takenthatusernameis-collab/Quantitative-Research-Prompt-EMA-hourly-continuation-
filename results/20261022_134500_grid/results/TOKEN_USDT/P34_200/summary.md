# EMA Hourly Continuation — TOKEN/USDT P34_200

**Symbol:** TOKEN/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 230 |
| net_profit_factor | 0.5593 |
| net_win_rate | 0.4391 |
| gross_profit_factor | 0.7894 |
| gross_win_rate | 0.4391 |
| sharpe_ratio | -3.7179 |
| sortino_ratio | -1.0792 |
| max_drawdown | 0.5319 |
| cagr | -0.3993 |
| net_avg_win | 63.1453 |
| net_avg_loss | -88.3877 |
| avg_hold_time_bars | 26.1826 |
| exposure | 0.5018 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
