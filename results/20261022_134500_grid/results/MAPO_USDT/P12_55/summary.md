# EMA Hourly Continuation — MAPO/USDT P12_55

**Symbol:** MAPO/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 470 |
| net_profit_factor | 0.2589 |
| net_win_rate | 0.3191 |
| gross_profit_factor | 0.7870 |
| gross_win_rate | 0.3596 |
| sharpe_ratio | -13.1725 |
| sortino_ratio | -5.6072 |
| max_drawdown | 0.9878 |
| cagr | -0.9595 |
| net_avg_win | 22.9963 |
| net_avg_loss | -41.6426 |
| avg_hold_time_bars | 10.4851 |
| exposure | 0.4107 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
