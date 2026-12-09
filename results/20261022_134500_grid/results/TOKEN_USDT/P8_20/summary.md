# EMA Hourly Continuation — TOKEN/USDT P8_20

**Symbol:** TOKEN/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 905 |
| net_profit_factor | 0.3907 |
| net_win_rate | 0.4210 |
| gross_profit_factor | 0.8382 |
| gross_win_rate | 0.4519 |
| sharpe_ratio | -12.3747 |
| sortino_ratio | -7.1485 |
| max_drawdown | 0.9926 |
| cagr | -0.9723 |
| net_avg_win | 16.7054 |
| net_avg_loss | -31.0901 |
| avg_hold_time_bars | 3.0431 |
| exposure | 0.2295 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
