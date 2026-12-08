# EMA Hourly Continuation — COOKIE/USDT P20_26

**Symbol:** COOKIE/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 618 |
| net_profit_factor | 0.2967 |
| net_win_rate | 0.3835 |
| gross_profit_factor | 0.7575 |
| gross_win_rate | 0.4385 |
| sharpe_ratio | -12.1374 |
| sortino_ratio | -5.8263 |
| max_drawdown | 0.9845 |
| cagr | -0.9519 |
| net_avg_win | 17.5188 |
| net_avg_loss | -36.7334 |
| avg_hold_time_bars | 2.4223 |
| exposure | 0.1247 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
