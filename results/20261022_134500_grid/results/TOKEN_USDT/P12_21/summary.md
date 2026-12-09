# EMA Hourly Continuation — TOKEN/USDT P12_21

**Symbol:** TOKEN/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 764 |
| net_profit_factor | 0.3342 |
| net_win_rate | 0.4084 |
| gross_profit_factor | 0.7735 |
| gross_win_rate | 0.4437 |
| sharpe_ratio | -12.6214 |
| sortino_ratio | -6.7353 |
| max_drawdown | 0.9911 |
| cagr | -0.9681 |
| net_avg_win | 15.9428 |
| net_avg_loss | -32.9313 |
| avg_hold_time_bars | 2.6361 |
| exposure | 0.1678 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
