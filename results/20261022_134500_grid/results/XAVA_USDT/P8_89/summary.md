# EMA Hourly Continuation — XAVA/USDT P8_89

**Symbol:** XAVA/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 326 |
| net_profit_factor | 0.3650 |
| net_win_rate | 0.4018 |
| gross_profit_factor | 0.8027 |
| gross_win_rate | 0.4417 |
| sharpe_ratio | -7.1659 |
| sortino_ratio | -2.4471 |
| max_drawdown | 0.8476 |
| cagr | -0.7245 |
| net_avg_win | 36.3767 |
| net_avg_loss | -66.9501 |
| avg_hold_time_bars | 23.5245 |
| exposure | 0.6391 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
