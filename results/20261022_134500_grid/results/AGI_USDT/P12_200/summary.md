# EMA Hourly Continuation — AGI/USDT P12_200

**Symbol:** AGI/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 205 |
| net_profit_factor | 0.7983 |
| net_win_rate | 0.5024 |
| gross_profit_factor | 1.0537 |
| gross_win_rate | 0.5122 |
| sharpe_ratio | -1.3187 |
| sortino_ratio | -0.3634 |
| max_drawdown | 0.2487 |
| cagr | -0.1561 |
| net_avg_win | 79.7375 |
| net_avg_loss | -100.8580 |
| avg_hold_time_bars | 42.6634 |
| exposure | 0.7288 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
