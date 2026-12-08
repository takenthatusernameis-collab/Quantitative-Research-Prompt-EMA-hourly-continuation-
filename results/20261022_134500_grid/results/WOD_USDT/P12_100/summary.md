# EMA Hourly Continuation — WOD/USDT P12_100

**Symbol:** WOD/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 384 |
| net_profit_factor | 0.4189 |
| net_win_rate | 0.4245 |
| gross_profit_factor | 0.7770 |
| gross_win_rate | 0.4401 |
| sharpe_ratio | -5.9712 |
| sortino_ratio | -2.1666 |
| max_drawdown | 0.7890 |
| cagr | -0.6745 |
| net_avg_win | 34.7199 |
| net_avg_loss | -61.1302 |
| avg_hold_time_bars | 17.0677 |
| exposure | 0.5462 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
