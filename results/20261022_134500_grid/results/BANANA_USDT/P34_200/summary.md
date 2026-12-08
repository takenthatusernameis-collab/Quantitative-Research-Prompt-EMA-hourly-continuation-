# EMA Hourly Continuation — BANANA/USDT P34_200

**Symbol:** BANANA/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 223 |
| net_profit_factor | 0.6297 |
| net_win_rate | 0.4709 |
| gross_profit_factor | 0.9200 |
| gross_win_rate | 0.4798 |
| sharpe_ratio | -2.8413 |
| sortino_ratio | -0.8052 |
| max_drawdown | 0.4379 |
| cagr | -0.3164 |
| net_avg_win | 66.1674 |
| net_avg_loss | -93.5031 |
| avg_hold_time_bars | 29.5202 |
| exposure | 0.5442 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
