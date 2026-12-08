# EMA Hourly Continuation — CCD/USDT P12_89

**Symbol:** CCD/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 661 |
| net_profit_factor | 0.4468 |
| net_win_rate | 0.4433 |
| gross_profit_factor | 0.9392 |
| gross_win_rate | 0.4675 |
| sharpe_ratio | -5.5114 |
| sortino_ratio | -1.9448 |
| max_drawdown | 0.9199 |
| cagr | -0.6316 |
| net_avg_win | 25.3461 |
| net_avg_loss | -45.1655 |
| avg_hold_time_bars | 15.9244 |
| exposure | 0.4763 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
