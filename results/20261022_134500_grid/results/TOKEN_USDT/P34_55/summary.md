# EMA Hourly Continuation — TOKEN/USDT P34_55

**Symbol:** TOKEN/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 498 |
| net_profit_factor | 0.3973 |
| net_win_rate | 0.4056 |
| gross_profit_factor | 0.8220 |
| gross_win_rate | 0.4217 |
| sharpe_ratio | -9.6959 |
| sortino_ratio | -4.1647 |
| max_drawdown | 0.9448 |
| cagr | -0.8793 |
| net_avg_win | 30.8317 |
| net_avg_loss | -52.9578 |
| avg_hold_time_bars | 3.5181 |
| exposure | 0.1460 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
