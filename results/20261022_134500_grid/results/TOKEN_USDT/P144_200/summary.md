# EMA Hourly Continuation — TOKEN/USDT P144_200

**Symbol:** TOKEN/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 235 |
| net_profit_factor | 0.5062 |
| net_win_rate | 0.4553 |
| gross_profit_factor | 0.8845 |
| gross_win_rate | 0.4723 |
| sharpe_ratio | -4.2834 |
| sortino_ratio | -1.2727 |
| max_drawdown | 0.5652 |
| cagr | -0.4492 |
| net_avg_win | 53.4788 |
| net_avg_loss | -88.3152 |
| avg_hold_time_bars | 4.9106 |
| exposure | 0.0962 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
