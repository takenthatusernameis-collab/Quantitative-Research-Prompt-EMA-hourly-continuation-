# EMA Hourly Continuation — ADX/USDT P21_144

**Symbol:** ADX/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 249 |
| net_profit_factor | 0.6321 |
| net_win_rate | 0.5141 |
| gross_profit_factor | 1.0640 |
| gross_win_rate | 0.5261 |
| sharpe_ratio | -2.7698 |
| sortino_ratio | -0.8291 |
| max_drawdown | 0.4995 |
| cagr | -0.3318 |
| net_avg_win | 56.9427 |
| net_avg_loss | -95.3033 |
| avg_hold_time_bars | 22.6948 |
| exposure | 0.4709 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
