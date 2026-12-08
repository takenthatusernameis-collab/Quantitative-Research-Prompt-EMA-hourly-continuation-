# EMA Hourly Continuation — NPC/USDT P8_89

**Symbol:** NPC/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 440 |
| net_profit_factor | 0.6476 |
| net_win_rate | 0.4614 |
| gross_profit_factor | 0.8577 |
| gross_win_rate | 0.4636 |
| sharpe_ratio | -3.8526 |
| sortino_ratio | -1.5423 |
| max_drawdown | 0.6363 |
| cagr | -0.5188 |
| net_avg_win | 57.2780 |
| net_avg_loss | -75.7630 |
| avg_hold_time_bars | 15.5636 |
| exposure | 0.5707 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
