# EMA Hourly Continuation — OVR/USDT P20_50

**Symbol:** OVR/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 340 |
| net_profit_factor | 0.3531 |
| net_win_rate | 0.4088 |
| gross_profit_factor | 0.7510 |
| gross_win_rate | 0.4529 |
| sharpe_ratio | -7.1905 |
| sortino_ratio | -2.5546 |
| max_drawdown | 0.8244 |
| cagr | -0.7177 |
| net_avg_win | 32.3223 |
| net_avg_loss | -63.3034 |
| avg_hold_time_bars | 7.5676 |
| exposure | 0.2144 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
