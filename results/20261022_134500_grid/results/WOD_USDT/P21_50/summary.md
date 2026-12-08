# EMA Hourly Continuation — WOD/USDT P21_50

**Symbol:** WOD/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 492 |
| net_profit_factor | 0.4024 |
| net_win_rate | 0.4167 |
| gross_profit_factor | 0.9077 |
| gross_win_rate | 0.4472 |
| sharpe_ratio | -7.8614 |
| sortino_ratio | -3.2800 |
| max_drawdown | 0.9011 |
| cagr | -0.8131 |
| net_avg_win | 29.5440 |
| net_avg_loss | -52.4430 |
| avg_hold_time_bars | 6.0467 |
| exposure | 0.2479 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
