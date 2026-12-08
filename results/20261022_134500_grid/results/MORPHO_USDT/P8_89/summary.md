# EMA Hourly Continuation — MORPHO/USDT P8_89

**Symbol:** MORPHO/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 428 |
| net_profit_factor | 0.4995 |
| net_win_rate | 0.4416 |
| gross_profit_factor | 0.7830 |
| gross_win_rate | 0.4533 |
| sharpe_ratio | -5.4553 |
| sortino_ratio | -2.1408 |
| max_drawdown | 0.7677 |
| cagr | -0.6441 |
| net_avg_win | 39.9849 |
| net_avg_loss | -63.2979 |
| avg_hold_time_bars | 16.6659 |
| exposure | 0.5944 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
