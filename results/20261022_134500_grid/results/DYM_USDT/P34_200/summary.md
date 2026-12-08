# EMA Hourly Continuation — DYM/USDT P34_200

**Symbol:** DYM/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 203 |
| net_profit_factor | 0.8513 |
| net_win_rate | 0.5172 |
| gross_profit_factor | 1.0660 |
| gross_win_rate | 0.5172 |
| sharpe_ratio | -0.9642 |
| sortino_ratio | -0.2665 |
| max_drawdown | 0.2882 |
| cagr | -0.1186 |
| net_avg_win | 86.6074 |
| net_avg_loss | -109.0014 |
| avg_hold_time_bars | 29.9163 |
| exposure | 0.5061 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
