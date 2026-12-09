# EMA Hourly Continuation — DENT/USDT P12_34

**Symbol:** DENT/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 907 |
| net_profit_factor | 0.3759 |
| net_win_rate | 0.3297 |
| gross_profit_factor | 0.6394 |
| gross_win_rate | 0.3385 |
| sharpe_ratio | -14.3596 |
| sortino_ratio | -8.2557 |
| max_drawdown | 0.9962 |
| cagr | -0.9826 |
| net_avg_win | 20.0637 |
| net_avg_loss | -26.2502 |
| avg_hold_time_bars | 3.7508 |
| exposure | 0.2835 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
