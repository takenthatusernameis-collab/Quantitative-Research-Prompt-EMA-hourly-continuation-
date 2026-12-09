# EMA Hourly Continuation — SPA/USDT P8_34

**Symbol:** SPA/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 639 |
| net_profit_factor | 0.2963 |
| net_win_rate | 0.3474 |
| gross_profit_factor | 0.5853 |
| gross_win_rate | 0.3599 |
| sharpe_ratio | -12.0902 |
| sortino_ratio | -5.8626 |
| max_drawdown | 0.9826 |
| cagr | -0.9469 |
| net_avg_win | 18.6300 |
| net_avg_loss | -33.4688 |
| avg_hold_time_bars | 5.7559 |
| exposure | 0.3065 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
