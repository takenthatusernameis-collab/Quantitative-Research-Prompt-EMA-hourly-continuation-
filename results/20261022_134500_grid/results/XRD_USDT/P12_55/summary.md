# EMA Hourly Continuation — XRD/USDT P12_55

**Symbol:** XRD/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 523 |
| net_profit_factor | 0.3997 |
| net_win_rate | 0.3920 |
| gross_profit_factor | 0.6661 |
| gross_win_rate | 0.4054 |
| sharpe_ratio | -8.1879 |
| sortino_ratio | -3.5403 |
| max_drawdown | 0.9133 |
| cagr | -0.8266 |
| net_avg_win | 29.5388 |
| net_avg_loss | -47.6359 |
| avg_hold_time_bars | 10.5143 |
| exposure | 0.4582 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
