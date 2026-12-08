# EMA Hourly Continuation — ACT/USDT P34_100

**Symbol:** ACT/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 287 |
| net_profit_factor | 0.6700 |
| net_win_rate | 0.4739 |
| gross_profit_factor | 0.9072 |
| gross_win_rate | 0.4739 |
| sharpe_ratio | -2.9245 |
| sortino_ratio | -0.9466 |
| max_drawdown | 0.4767 |
| cagr | -0.3599 |
| net_avg_win | 68.2722 |
| net_avg_loss | -91.7727 |
| avg_hold_time_bars | 13.2613 |
| exposure | 0.3172 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
