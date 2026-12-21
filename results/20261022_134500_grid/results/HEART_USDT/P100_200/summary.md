# EMA Hourly Continuation — HEART/USDT P100_200

**Symbol:** HEART/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 261 |
| net_profit_factor | 0.5363 |
| net_win_rate | 0.4406 |
| gross_profit_factor | 0.7666 |
| gross_win_rate | 0.4406 |
| sharpe_ratio | -3.0273 |
| sortino_ratio | -0.6814 |
| max_drawdown | 0.5870 |
| cagr | -0.2836 |
| net_avg_win | 57.0517 |
| net_avg_loss | -83.7916 |
| avg_hold_time_bars | 17.3065 |
| exposure | 0.2053 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
