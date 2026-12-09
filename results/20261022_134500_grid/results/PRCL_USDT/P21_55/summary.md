# EMA Hourly Continuation — PRCL/USDT P21_55

**Symbol:** PRCL/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 590 |
| net_profit_factor | 0.5828 |
| net_win_rate | 0.4424 |
| gross_profit_factor | 0.9268 |
| gross_win_rate | 0.4559 |
| sharpe_ratio | -7.0557 |
| sortino_ratio | -3.2379 |
| max_drawdown | 0.8892 |
| cagr | -0.7941 |
| net_avg_win | 47.4946 |
| net_avg_loss | -64.6454 |
| avg_hold_time_bars | 4.5254 |
| exposure | 0.2207 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
