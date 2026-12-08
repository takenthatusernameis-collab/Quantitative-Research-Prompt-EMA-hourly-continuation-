# EMA Hourly Continuation — TLM/USDT P50_100

**Symbol:** TLM/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 367 |
| net_profit_factor | 0.4014 |
| net_win_rate | 0.4005 |
| gross_profit_factor | 0.7352 |
| gross_win_rate | 0.4114 |
| sharpe_ratio | -7.3588 |
| sortino_ratio | -2.6995 |
| max_drawdown | 0.8359 |
| cagr | -0.7287 |
| net_avg_win | 38.0960 |
| net_avg_loss | -63.4087 |
| avg_hold_time_bars | 6.2888 |
| exposure | 0.1908 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
