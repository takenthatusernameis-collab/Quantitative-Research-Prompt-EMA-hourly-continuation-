# EMA Hourly Continuation — SUPRA/USDT P20_21

**Symbol:** SUPRA/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 754 |
| net_profit_factor | 0.2018 |
| net_win_rate | 0.2440 |
| gross_profit_factor | 0.6254 |
| gross_win_rate | 0.2905 |
| sharpe_ratio | -19.8533 |
| sortino_ratio | -11.0419 |
| max_drawdown | 0.9998 |
| cagr | -0.9979 |
| net_avg_win | 13.7386 |
| net_avg_loss | -21.9750 |
| avg_hold_time_bars | 1.5146 |
| exposure | 0.0952 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
