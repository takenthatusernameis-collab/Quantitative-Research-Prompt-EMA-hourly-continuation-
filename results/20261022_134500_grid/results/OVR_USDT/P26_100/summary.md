# EMA Hourly Continuation — OVR/USDT P26_100

**Symbol:** OVR/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 241 |
| net_profit_factor | 0.5006 |
| net_win_rate | 0.4564 |
| gross_profit_factor | 0.8663 |
| gross_win_rate | 0.4689 |
| sharpe_ratio | -4.2995 |
| sortino_ratio | -1.2680 |
| max_drawdown | 0.6049 |
| cagr | -0.4648 |
| net_avg_win | 52.4134 |
| net_avg_loss | -87.9233 |
| avg_hold_time_bars | 14.6183 |
| exposure | 0.2936 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
