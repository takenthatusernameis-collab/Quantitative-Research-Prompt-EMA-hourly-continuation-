# EMA Hourly Continuation — XAVA/USDT P55_89

**Symbol:** XAVA/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 275 |
| net_profit_factor | 0.1697 |
| net_win_rate | 0.3345 |
| gross_profit_factor | 0.5449 |
| gross_win_rate | 0.3745 |
| sharpe_ratio | -9.9283 |
| sortino_ratio | -3.2802 |
| max_drawdown | 0.9177 |
| cagr | -0.8375 |
| net_avg_win | 20.3770 |
| net_avg_loss | -60.3537 |
| avg_hold_time_bars | 6.2873 |
| exposure | 0.1441 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
