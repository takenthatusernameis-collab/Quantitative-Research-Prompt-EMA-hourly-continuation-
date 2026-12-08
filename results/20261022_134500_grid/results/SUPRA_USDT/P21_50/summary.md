# EMA Hourly Continuation — SUPRA/USDT P21_50

**Symbol:** SUPRA/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 673 |
| net_profit_factor | 0.5072 |
| net_win_rate | 0.4042 |
| gross_profit_factor | 0.7928 |
| gross_win_rate | 0.4056 |
| sharpe_ratio | -9.0039 |
| sortino_ratio | -4.4366 |
| max_drawdown | 0.9512 |
| cagr | -0.8851 |
| net_avg_win | 35.8885 |
| net_avg_loss | -47.9940 |
| avg_hold_time_bars | 3.3328 |
| exposure | 0.1869 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
