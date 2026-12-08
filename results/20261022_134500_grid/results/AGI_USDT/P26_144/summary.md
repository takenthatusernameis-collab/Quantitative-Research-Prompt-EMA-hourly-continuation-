# EMA Hourly Continuation — AGI/USDT P26_144

**Symbol:** AGI/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 246 |
| net_profit_factor | 0.6249 |
| net_win_rate | 0.4675 |
| gross_profit_factor | 0.9138 |
| gross_win_rate | 0.4797 |
| sharpe_ratio | -2.9494 |
| sortino_ratio | -0.8804 |
| max_drawdown | 0.4367 |
| cagr | -0.3394 |
| net_avg_win | 62.7672 |
| net_avg_loss | -88.1754 |
| avg_hold_time_bars | 24.5447 |
| exposure | 0.5032 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
