# EMA Hourly Continuation — VERONA/USDT P89_100

**Symbol:** VERONA/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 277 |
| net_profit_factor | 0.2446 |
| net_win_rate | 0.3718 |
| gross_profit_factor | 0.6817 |
| gross_win_rate | 0.4188 |
| sharpe_ratio | -8.4550 |
| sortino_ratio | -2.7515 |
| max_drawdown | 0.8580 |
| cagr | -0.7595 |
| net_avg_win | 26.9808 |
| net_avg_loss | -65.2829 |
| avg_hold_time_bars | 3.2202 |
| exposure | 0.0743 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
