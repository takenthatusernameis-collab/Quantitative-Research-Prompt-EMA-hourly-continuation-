# EMA Hourly Continuation — DYM/USDT P8_20

**Symbol:** DYM/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 767 |
| net_profit_factor | 0.4549 |
| net_win_rate | 0.4602 |
| gross_profit_factor | 0.8828 |
| gross_win_rate | 0.4850 |
| sharpe_ratio | -8.4513 |
| sortino_ratio | -4.4602 |
| max_drawdown | 0.9558 |
| cagr | -0.8869 |
| net_avg_win | 22.4494 |
| net_avg_loss | -42.0763 |
| avg_hold_time_bars | 4.0026 |
| exposure | 0.2558 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
