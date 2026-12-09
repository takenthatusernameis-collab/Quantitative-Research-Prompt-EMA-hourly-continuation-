# EMA Hourly Continuation — KRL/USDT P34_200

**Symbol:** KRL/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 119 |
| net_profit_factor | 0.4663 |
| net_win_rate | 0.4958 |
| gross_profit_factor | 1.1597 |
| gross_win_rate | 0.5378 |
| sharpe_ratio | -3.3090 |
| sortino_ratio | -0.6752 |
| max_drawdown | 0.4182 |
| cagr | -0.3028 |
| net_avg_win | 57.7410 |
| net_avg_loss | -121.7535 |
| avg_hold_time_bars | 53.4706 |
| exposure | 0.5302 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
