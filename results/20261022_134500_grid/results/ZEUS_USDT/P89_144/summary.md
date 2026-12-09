# EMA Hourly Continuation — ZEUS/USDT P89_144

**Symbol:** ZEUS/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 395 |
| net_profit_factor | 0.4464 |
| net_win_rate | 0.3468 |
| gross_profit_factor | 0.6758 |
| gross_win_rate | 0.3494 |
| sharpe_ratio | -8.6178 |
| sortino_ratio | -3.2884 |
| max_drawdown | 0.8889 |
| cagr | -0.7964 |
| net_avg_win | 52.2107 |
| net_avg_loss | -62.1021 |
| avg_hold_time_bars | 5.6380 |
| exposure | 0.1856 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
