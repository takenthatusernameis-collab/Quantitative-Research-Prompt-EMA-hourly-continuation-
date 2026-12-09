# EMA Hourly Continuation — DENT/USDT P8_21

**Symbol:** DENT/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1065 |
| net_profit_factor | 0.3495 |
| net_win_rate | 0.3399 |
| gross_profit_factor | 0.7030 |
| gross_win_rate | 0.3474 |
| sharpe_ratio | -16.0676 |
| sortino_ratio | -10.0405 |
| max_drawdown | 0.9989 |
| cagr | -0.9931 |
| net_avg_win | 14.8264 |
| net_avg_loss | -21.8438 |
| avg_hold_time_bars | 3.0817 |
| exposure | 0.2735 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
