# EMA Hourly Continuation — WOD/USDT P20_55

**Symbol:** WOD/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 449 |
| net_profit_factor | 0.4224 |
| net_win_rate | 0.4254 |
| gross_profit_factor | 0.8834 |
| gross_win_rate | 0.4499 |
| sharpe_ratio | -6.9871 |
| sortino_ratio | -2.7780 |
| max_drawdown | 0.8570 |
| cagr | -0.7553 |
| net_avg_win | 32.7193 |
| net_avg_loss | -57.3463 |
| avg_hold_time_bars | 8.1960 |
| exposure | 0.3067 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
