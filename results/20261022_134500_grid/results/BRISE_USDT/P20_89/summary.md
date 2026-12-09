# EMA Hourly Continuation — BRISE/USDT P20_89

**Symbol:** BRISE/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 559 |
| net_profit_factor | 0.4077 |
| net_win_rate | 0.3524 |
| gross_profit_factor | 0.6129 |
| gross_win_rate | 0.3524 |
| sharpe_ratio | -9.6524 |
| sortino_ratio | -4.3954 |
| max_drawdown | 0.9428 |
| cagr | -0.8729 |
| net_avg_win | 32.8689 |
| net_avg_loss | -43.8733 |
| avg_hold_time_bars | 8.0340 |
| exposure | 0.3743 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
