# EMA Hourly Continuation — COOKIE/USDT P20_100

**Symbol:** COOKIE/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 385 |
| net_profit_factor | 0.5447 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.7792 |
| gross_win_rate | 0.4286 |
| sharpe_ratio | -5.3899 |
| sortino_ratio | -2.0164 |
| max_drawdown | 0.7341 |
| cagr | -0.6143 |
| net_avg_win | 52.8542 |
| net_avg_loss | -72.7699 |
| avg_hold_time_bars | 13.1065 |
| exposure | 0.4205 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
