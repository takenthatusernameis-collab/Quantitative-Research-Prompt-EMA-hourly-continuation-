# EMA Hourly Continuation — NPC/USDT P50_200

**Symbol:** NPC/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 217 |
| net_profit_factor | 0.6951 |
| net_win_rate | 0.4885 |
| gross_profit_factor | 0.9387 |
| gross_win_rate | 0.4931 |
| sharpe_ratio | -2.0506 |
| sortino_ratio | -0.5755 |
| max_drawdown | 0.3629 |
| cagr | -0.2393 |
| net_avg_win | 67.1922 |
| net_avg_loss | -92.3162 |
| avg_hold_time_bars | 17.9724 |
| exposure | 0.3250 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
