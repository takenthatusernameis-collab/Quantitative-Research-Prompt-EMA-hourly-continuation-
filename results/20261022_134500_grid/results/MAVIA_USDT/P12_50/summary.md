# EMA Hourly Continuation — MAVIA/USDT P12_50

**Symbol:** MAVIA/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 660 |
| net_profit_factor | 0.4964 |
| net_win_rate | 0.4273 |
| gross_profit_factor | 0.8170 |
| gross_win_rate | 0.4379 |
| sharpe_ratio | -8.3796 |
| sortino_ratio | -4.1182 |
| max_drawdown | 0.9396 |
| cagr | -0.8626 |
| net_avg_win | 32.6423 |
| net_avg_loss | -49.0622 |
| avg_hold_time_bars | 7.1788 |
| exposure | 0.3948 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
