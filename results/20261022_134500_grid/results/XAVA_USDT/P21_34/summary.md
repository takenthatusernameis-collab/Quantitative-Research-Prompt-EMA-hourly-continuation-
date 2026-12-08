# EMA Hourly Continuation — XAVA/USDT P21_34

**Symbol:** XAVA/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 508 |
| net_profit_factor | 0.1042 |
| net_win_rate | 0.2303 |
| gross_profit_factor | 0.5167 |
| gross_win_rate | 0.3091 |
| sharpe_ratio | -16.9936 |
| sortino_ratio | -8.0422 |
| max_drawdown | 0.9979 |
| cagr | -0.9887 |
| net_avg_win | 9.9206 |
| net_avg_loss | -28.4887 |
| avg_hold_time_bars | 4.8425 |
| exposure | 0.2050 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
