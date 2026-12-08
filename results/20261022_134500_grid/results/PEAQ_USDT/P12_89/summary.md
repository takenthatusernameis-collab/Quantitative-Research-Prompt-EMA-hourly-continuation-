# EMA Hourly Continuation — PEAQ/USDT P12_89

**Symbol:** PEAQ/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 417 |
| net_profit_factor | 0.7510 |
| net_win_rate | 0.5156 |
| gross_profit_factor | 1.0300 |
| gross_win_rate | 0.5156 |
| sharpe_ratio | -2.2336 |
| sortino_ratio | -0.8779 |
| max_drawdown | 0.5143 |
| cagr | -0.3390 |
| net_avg_win | 60.7160 |
| net_avg_loss | -86.0493 |
| avg_hold_time_bars | 14.9544 |
| exposure | 0.5197 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
