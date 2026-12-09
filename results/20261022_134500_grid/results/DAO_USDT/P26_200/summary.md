# EMA Hourly Continuation — DAO/USDT P26_200

**Symbol:** DAO/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 345 |
| net_profit_factor | 0.2299 |
| net_win_rate | 0.2986 |
| gross_profit_factor | 0.3673 |
| gross_win_rate | 0.3101 |
| sharpe_ratio | -8.9683 |
| sortino_ratio | -3.1964 |
| max_drawdown | 0.8835 |
| cagr | -0.7856 |
| net_avg_win | 25.4680 |
| net_avg_loss | -47.1493 |
| avg_hold_time_bars | 19.1478 |
| exposure | 0.5505 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
