# EMA Hourly Continuation — FORT/USDT P34_55

**Symbol:** FORT/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 449 |
| net_profit_factor | 0.3973 |
| net_win_rate | 0.4031 |
| gross_profit_factor | 0.9103 |
| gross_win_rate | 0.4321 |
| sharpe_ratio | -8.2546 |
| sortino_ratio | -3.3353 |
| max_drawdown | 0.9000 |
| cagr | -0.8069 |
| net_avg_win | 32.6591 |
| net_avg_loss | -55.5193 |
| avg_hold_time_bars | 5.0312 |
| exposure | 0.1867 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
