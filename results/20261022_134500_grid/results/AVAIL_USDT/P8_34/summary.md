# EMA Hourly Continuation — AVAIL/USDT P8_34

**Symbol:** AVAIL/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 702 |
| net_profit_factor | 0.3237 |
| net_win_rate | 0.3675 |
| gross_profit_factor | 0.6943 |
| gross_win_rate | 0.3946 |
| sharpe_ratio | -12.6681 |
| sortino_ratio | -6.4545 |
| max_drawdown | 0.9890 |
| cagr | -0.9627 |
| net_avg_win | 18.3498 |
| net_avg_loss | -32.9364 |
| avg_hold_time_bars | 6.5342 |
| exposure | 0.3822 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
