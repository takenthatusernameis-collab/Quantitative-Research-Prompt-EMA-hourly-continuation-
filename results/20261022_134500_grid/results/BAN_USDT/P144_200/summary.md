# EMA Hourly Continuation — BAN/USDT P144_200

**Symbol:** BAN/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 316 |
| net_profit_factor | 0.3589 |
| net_win_rate | 0.3829 |
| gross_profit_factor | 0.7738 |
| gross_win_rate | 0.4272 |
| sharpe_ratio | -8.0620 |
| sortino_ratio | -2.7696 |
| max_drawdown | 0.8594 |
| cagr | -0.7528 |
| net_avg_win | 39.4437 |
| net_avg_loss | -68.1977 |
| avg_hold_time_bars | 4.0981 |
| exposure | 0.1079 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
