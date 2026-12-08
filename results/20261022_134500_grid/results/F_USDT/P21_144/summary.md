# EMA Hourly Continuation — F/USDT P21_144

**Symbol:** F/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 287 |
| net_profit_factor | 0.5714 |
| net_win_rate | 0.4390 |
| gross_profit_factor | 0.8484 |
| gross_win_rate | 0.4425 |
| sharpe_ratio | -4.5248 |
| sortino_ratio | -1.4459 |
| max_drawdown | 0.6459 |
| cagr | -0.5077 |
| net_avg_win | 65.7316 |
| net_avg_loss | -90.0226 |
| avg_hold_time_bars | 23.6098 |
| exposure | 0.5647 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
