# EMA Hourly Continuation — C98/USDT P26_200

**Symbol:** C98/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 217 |
| net_profit_factor | 0.6227 |
| net_win_rate | 0.4747 |
| gross_profit_factor | 0.8955 |
| gross_win_rate | 0.4793 |
| sharpe_ratio | -2.7253 |
| sortino_ratio | -0.7736 |
| max_drawdown | 0.4142 |
| cagr | -0.3006 |
| net_avg_win | 62.0480 |
| net_avg_loss | -90.0290 |
| avg_hold_time_bars | 34.0783 |
| exposure | 0.6162 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
