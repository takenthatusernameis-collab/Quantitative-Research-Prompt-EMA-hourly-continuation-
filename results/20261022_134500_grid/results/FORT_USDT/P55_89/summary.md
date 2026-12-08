# EMA Hourly Continuation — FORT/USDT P55_89

**Symbol:** FORT/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 370 |
| net_profit_factor | 0.3368 |
| net_win_rate | 0.3757 |
| gross_profit_factor | 0.6518 |
| gross_win_rate | 0.3838 |
| sharpe_ratio | -8.0802 |
| sortino_ratio | -2.9824 |
| max_drawdown | 0.8623 |
| cagr | -0.7622 |
| net_avg_win | 31.5013 |
| net_avg_loss | -56.2864 |
| avg_hold_time_bars | 6.2081 |
| exposure | 0.1899 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
