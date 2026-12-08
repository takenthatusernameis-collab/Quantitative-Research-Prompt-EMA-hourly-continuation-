# EMA Hourly Continuation — SUPRA/USDT P8_34

**Symbol:** SUPRA/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 939 |
| net_profit_factor | 0.5931 |
| net_win_rate | 0.4058 |
| gross_profit_factor | 0.9013 |
| gross_win_rate | 0.4068 |
| sharpe_ratio | -10.4947 |
| sortino_ratio | -6.0969 |
| max_drawdown | 0.9846 |
| cagr | -0.9493 |
| net_avg_win | 37.6097 |
| net_avg_loss | -43.2992 |
| avg_hold_time_bars | 3.7849 |
| exposure | 0.2962 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
