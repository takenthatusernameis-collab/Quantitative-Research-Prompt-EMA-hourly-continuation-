# EMA Hourly Continuation — DMTR/USDT P50_55

**Symbol:** DMTR/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 318 |
| net_profit_factor | 0.1902 |
| net_win_rate | 0.3679 |
| gross_profit_factor | 0.7899 |
| gross_win_rate | 0.4560 |
| sharpe_ratio | -9.8849 |
| sortino_ratio | -3.4937 |
| max_drawdown | 0.9252 |
| cagr | -0.8472 |
| net_avg_win | 18.5399 |
| net_avg_loss | -56.7490 |
| avg_hold_time_bars | 2.7044 |
| exposure | 0.0717 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
