# EMA Hourly Continuation — DMTR/USDT P20_55

**Symbol:** DMTR/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 417 |
| net_profit_factor | 0.5372 |
| net_win_rate | 0.4628 |
| gross_profit_factor | 0.9906 |
| gross_win_rate | 0.4820 |
| sharpe_ratio | -5.5762 |
| sortino_ratio | -2.1480 |
| max_drawdown | 0.7776 |
| cagr | -0.6558 |
| net_avg_win | 46.1968 |
| net_avg_loss | -74.0884 |
| avg_hold_time_bars | 6.4460 |
| exposure | 0.2240 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
