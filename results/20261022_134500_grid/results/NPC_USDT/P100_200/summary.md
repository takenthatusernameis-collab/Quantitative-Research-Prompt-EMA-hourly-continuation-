# EMA Hourly Continuation — NPC/USDT P100_200

**Symbol:** NPC/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 206 |
| net_profit_factor | 0.6149 |
| net_win_rate | 0.4757 |
| gross_profit_factor | 0.8753 |
| gross_win_rate | 0.4757 |
| sharpe_ratio | -2.7541 |
| sortino_ratio | -0.7496 |
| max_drawdown | 0.4248 |
| cagr | -0.3053 |
| net_avg_win | 63.9971 |
| net_avg_loss | -94.4403 |
| avg_hold_time_bars | 8.1505 |
| exposure | 0.1399 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
