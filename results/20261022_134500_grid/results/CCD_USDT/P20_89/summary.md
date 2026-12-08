# EMA Hourly Continuation — CCD/USDT P20_89

**Symbol:** CCD/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 637 |
| net_profit_factor | 0.4833 |
| net_win_rate | 0.4553 |
| gross_profit_factor | 0.9103 |
| gross_win_rate | 0.4710 |
| sharpe_ratio | -4.9768 |
| sortino_ratio | -1.7412 |
| max_drawdown | 0.8895 |
| cagr | -0.5805 |
| net_avg_win | 28.6446 |
| net_avg_loss | -49.5369 |
| avg_hold_time_bars | 12.3469 |
| exposure | 0.3559 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
