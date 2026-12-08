# EMA Hourly Continuation — ELA/USDT P26_50

**Symbol:** ELA/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 578 |
| net_profit_factor | 0.2662 |
| net_win_rate | 0.3495 |
| gross_profit_factor | 0.5559 |
| gross_win_rate | 0.3651 |
| sharpe_ratio | -11.6754 |
| sortino_ratio | -5.4250 |
| max_drawdown | 0.9754 |
| cagr | -0.9324 |
| net_avg_win | 17.5087 |
| net_avg_loss | -35.3379 |
| avg_hold_time_bars | 4.0173 |
| exposure | 0.1935 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
