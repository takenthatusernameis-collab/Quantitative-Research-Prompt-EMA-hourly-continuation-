# EMA Hourly Continuation — SPA/USDT P50_144

**Symbol:** SPA/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 300 |
| net_profit_factor | 0.4462 |
| net_win_rate | 0.4300 |
| gross_profit_factor | 0.7596 |
| gross_win_rate | 0.4433 |
| sharpe_ratio | -5.3439 |
| sortino_ratio | -1.7796 |
| max_drawdown | 0.6955 |
| cagr | -0.5690 |
| net_avg_win | 42.7386 |
| net_avg_loss | -72.2555 |
| avg_hold_time_bars | 13.3533 |
| exposure | 0.3338 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
