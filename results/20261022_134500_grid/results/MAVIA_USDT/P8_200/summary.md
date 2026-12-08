# EMA Hourly Continuation — MAVIA/USDT P8_200

**Symbol:** MAVIA/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 262 |
| net_profit_factor | 0.6249 |
| net_win_rate | 0.4733 |
| gross_profit_factor | 0.9144 |
| gross_win_rate | 0.4809 |
| sharpe_ratio | -3.1627 |
| sortino_ratio | -0.9616 |
| max_drawdown | 0.5272 |
| cagr | -0.3788 |
| net_avg_win | 64.3728 |
| net_avg_loss | -92.5597 |
| avg_hold_time_bars | 35.3702 |
| exposure | 0.7722 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
