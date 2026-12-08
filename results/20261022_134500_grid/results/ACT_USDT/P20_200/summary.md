# EMA Hourly Continuation — ACT/USDT P20_200

**Symbol:** ACT/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 182 |
| net_profit_factor | 0.6684 |
| net_win_rate | 0.4615 |
| gross_profit_factor | 0.8588 |
| gross_win_rate | 0.4615 |
| sharpe_ratio | -2.2531 |
| sortino_ratio | -0.5794 |
| max_drawdown | 0.3208 |
| cagr | -0.2361 |
| net_avg_win | 74.0095 |
| net_avg_loss | -94.9120 |
| avg_hold_time_bars | 43.7637 |
| exposure | 0.6637 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
