# EMA Hourly Continuation — SUPRA/USDT P50_89

**Symbol:** SUPRA/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 452 |
| net_profit_factor | 0.4077 |
| net_win_rate | 0.3827 |
| gross_profit_factor | 0.6445 |
| gross_win_rate | 0.3872 |
| sharpe_ratio | -8.2439 |
| sortino_ratio | -3.3326 |
| max_drawdown | 0.8992 |
| cagr | -0.8088 |
| net_avg_win | 35.6656 |
| net_avg_loss | -54.2408 |
| avg_hold_time_bars | 3.8938 |
| exposure | 0.1467 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
