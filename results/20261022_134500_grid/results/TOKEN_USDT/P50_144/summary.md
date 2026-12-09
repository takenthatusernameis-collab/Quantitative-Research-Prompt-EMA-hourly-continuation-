# EMA Hourly Continuation — TOKEN/USDT P50_144

**Symbol:** TOKEN/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 294 |
| net_profit_factor | 0.5570 |
| net_win_rate | 0.4694 |
| gross_profit_factor | 0.9273 |
| gross_win_rate | 0.4830 |
| sharpe_ratio | -4.2131 |
| sortino_ratio | -1.3769 |
| max_drawdown | 0.6111 |
| cagr | -0.4878 |
| net_avg_win | 54.6837 |
| net_avg_loss | -86.8415 |
| avg_hold_time_bars | 11.5442 |
| exposure | 0.2828 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
