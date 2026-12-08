# EMA Hourly Continuation — SUPRA/USDT P12_26

**Symbol:** SUPRA/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 899 |
| net_profit_factor | 0.5142 |
| net_win_rate | 0.3826 |
| gross_profit_factor | 0.8845 |
| gross_win_rate | 0.3871 |
| sharpe_ratio | -12.6647 |
| sortino_ratio | -7.2523 |
| max_drawdown | 0.9936 |
| cagr | -0.9732 |
| net_avg_win | 30.5524 |
| net_avg_loss | -36.8282 |
| avg_hold_time_bars | 2.6029 |
| exposure | 0.1950 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
