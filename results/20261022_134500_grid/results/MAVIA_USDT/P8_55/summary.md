# EMA Hourly Continuation — MAVIA/USDT P8_55

**Symbol:** MAVIA/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 633 |
| net_profit_factor | 0.4524 |
| net_win_rate | 0.4234 |
| gross_profit_factor | 0.7383 |
| gross_win_rate | 0.4313 |
| sharpe_ratio | -8.0652 |
| sortino_ratio | -3.8707 |
| max_drawdown | 0.9256 |
| cagr | -0.8473 |
| net_avg_win | 28.4740 |
| net_avg_loss | -46.2164 |
| avg_hold_time_bars | 9.7757 |
| exposure | 0.5157 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
