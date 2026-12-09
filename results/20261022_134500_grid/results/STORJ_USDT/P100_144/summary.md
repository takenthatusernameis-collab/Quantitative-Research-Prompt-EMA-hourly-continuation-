# EMA Hourly Continuation — STORJ/USDT P100_144

**Symbol:** STORJ/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 327 |
| net_profit_factor | 0.3927 |
| net_win_rate | 0.4067 |
| gross_profit_factor | 0.8238 |
| gross_win_rate | 0.4343 |
| sharpe_ratio | -6.9017 |
| sortino_ratio | -2.4171 |
| max_drawdown | 0.8060 |
| cagr | -0.6856 |
| net_avg_win | 38.6537 |
| net_avg_loss | -67.4811 |
| avg_hold_time_bars | 4.6361 |
| exposure | 0.1263 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
