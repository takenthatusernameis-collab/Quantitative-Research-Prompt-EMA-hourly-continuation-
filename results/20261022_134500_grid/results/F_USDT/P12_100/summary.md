# EMA Hourly Continuation — F/USDT P12_100

**Symbol:** F/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 403 |
| net_profit_factor | 0.6495 |
| net_win_rate | 0.4864 |
| gross_profit_factor | 1.0008 |
| gross_win_rate | 0.4988 |
| sharpe_ratio | -3.8465 |
| sortino_ratio | -1.4759 |
| max_drawdown | 0.6298 |
| cagr | -0.5037 |
| net_avg_win | 58.3326 |
| net_avg_loss | -85.0377 |
| avg_hold_time_bars | 16.2655 |
| exposure | 0.5463 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
