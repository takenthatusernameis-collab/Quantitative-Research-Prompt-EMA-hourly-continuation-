# EMA Hourly Continuation — OVR/USDT P20_34

**Symbol:** OVR/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 409 |
| net_profit_factor | 0.1970 |
| net_win_rate | 0.3716 |
| gross_profit_factor | 0.5911 |
| gross_win_rate | 0.4279 |
| sharpe_ratio | -11.0362 |
| sortino_ratio | -4.3805 |
| max_drawdown | 0.9623 |
| cagr | -0.9080 |
| net_avg_win | 15.5263 |
| net_avg_loss | -46.6128 |
| avg_hold_time_bars | 4.0342 |
| exposure | 0.1375 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
