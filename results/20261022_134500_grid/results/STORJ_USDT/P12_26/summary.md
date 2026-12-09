# EMA Hourly Continuation — STORJ/USDT P12_26

**Symbol:** STORJ/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 803 |
| net_profit_factor | 0.2863 |
| net_win_rate | 0.3462 |
| gross_profit_factor | 0.6930 |
| gross_win_rate | 0.3848 |
| sharpe_ratio | -14.3616 |
| sortino_ratio | -7.8711 |
| max_drawdown | 0.9954 |
| cagr | -0.9803 |
| net_avg_win | 14.3623 |
| net_avg_loss | -26.5652 |
| avg_hold_time_bars | 3.4956 |
| exposure | 0.2339 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
