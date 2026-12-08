# EMA Hourly Continuation — ACT/USDT P8_200

**Symbol:** ACT/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 212 |
| net_profit_factor | 0.5664 |
| net_win_rate | 0.4340 |
| gross_profit_factor | 0.7508 |
| gross_win_rate | 0.4387 |
| sharpe_ratio | -3.2506 |
| sortino_ratio | -0.8935 |
| max_drawdown | 0.4545 |
| cagr | -0.3460 |
| net_avg_win | 62.6179 |
| net_avg_loss | -84.7552 |
| avg_hold_time_bars | 43.7689 |
| exposure | 0.7732 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
