# EMA Hourly Continuation — ESE/USDT P55_100

**Symbol:** ESE/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 594 |
| net_profit_factor | 0.3930 |
| net_win_rate | 0.4108 |
| gross_profit_factor | 0.6683 |
| gross_win_rate | 0.4226 |
| sharpe_ratio | -6.1148 |
| sortino_ratio | -2.0987 |
| max_drawdown | 0.9248 |
| cagr | -0.6389 |
| net_avg_win | 24.4761 |
| net_avg_loss | -43.4221 |
| avg_hold_time_bars | 6.8316 |
| exposure | 0.1845 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
