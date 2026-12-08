# EMA Hourly Continuation — GAS/USDT P8_144

**Symbol:** GAS/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 208 |
| net_profit_factor | 0.5024 |
| net_win_rate | 0.4183 |
| gross_profit_factor | 0.7570 |
| gross_win_rate | 0.4231 |
| sharpe_ratio | -4.2947 |
| sortino_ratio | -1.1793 |
| max_drawdown | 0.5514 |
| cagr | -0.4335 |
| net_avg_win | 62.7744 |
| net_avg_loss | -89.8329 |
| avg_hold_time_bars | 45.3654 |
| exposure | 0.7863 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
