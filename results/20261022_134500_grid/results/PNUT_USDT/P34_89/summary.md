# EMA Hourly Continuation — PNUT/USDT P34_89

**Symbol:** PNUT/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 403 |
| net_profit_factor | 0.5350 |
| net_win_rate | 0.4144 |
| gross_profit_factor | 0.8233 |
| gross_win_rate | 0.4293 |
| sharpe_ratio | -6.2609 |
| sortino_ratio | -2.3966 |
| max_drawdown | 0.7940 |
| cagr | -0.6815 |
| net_avg_win | 54.6990 |
| net_avg_loss | -72.3512 |
| avg_hold_time_bars | 8.5757 |
| exposure | 0.2856 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
