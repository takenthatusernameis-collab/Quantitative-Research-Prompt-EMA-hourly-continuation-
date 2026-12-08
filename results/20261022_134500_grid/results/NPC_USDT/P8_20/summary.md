# EMA Hourly Continuation — NPC/USDT P8_20

**Symbol:** NPC/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 843 |
| net_profit_factor | 0.4826 |
| net_win_rate | 0.4270 |
| gross_profit_factor | 0.8317 |
| gross_win_rate | 0.4342 |
| sharpe_ratio | -10.2208 |
| sortino_ratio | -5.6681 |
| max_drawdown | 0.9792 |
| cagr | -0.9393 |
| net_avg_win | 25.3507 |
| net_avg_loss | -39.1525 |
| avg_hold_time_bars | 3.1056 |
| exposure | 0.2182 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
