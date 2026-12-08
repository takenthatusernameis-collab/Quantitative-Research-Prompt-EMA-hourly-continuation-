# EMA Hourly Continuation — WELL/USDT P26_89

**Symbol:** WELL/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 338 |
| net_profit_factor | 0.5588 |
| net_win_rate | 0.4527 |
| gross_profit_factor | 0.8892 |
| gross_win_rate | 0.4615 |
| sharpe_ratio | -4.8725 |
| sortino_ratio | -1.7072 |
| max_drawdown | 0.6833 |
| cagr | -0.5650 |
| net_avg_win | 56.3233 |
| net_avg_loss | -83.3528 |
| avg_hold_time_bars | 12.3757 |
| exposure | 0.3486 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
