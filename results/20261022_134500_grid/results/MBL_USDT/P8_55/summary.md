# EMA Hourly Continuation — MBL/USDT P8_55

**Symbol:** MBL/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 636 |
| net_profit_factor | 0.2622 |
| net_win_rate | 0.3774 |
| gross_profit_factor | 0.5993 |
| gross_win_rate | 0.4072 |
| sharpe_ratio | -11.0777 |
| sortino_ratio | -5.3356 |
| max_drawdown | 0.9750 |
| cagr | -0.9305 |
| net_avg_win | 14.4353 |
| net_avg_loss | -33.3657 |
| avg_hold_time_bars | 9.8947 |
| exposure | 0.5201 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
