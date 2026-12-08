# EMA Hourly Continuation — NATIX/USDT P55_89

**Symbol:** NATIX/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 335 |
| net_profit_factor | 0.3099 |
| net_win_rate | 0.3701 |
| gross_profit_factor | 0.6341 |
| gross_win_rate | 0.3701 |
| sharpe_ratio | -8.2674 |
| sortino_ratio | -2.8886 |
| max_drawdown | 0.8671 |
| cagr | -0.7708 |
| net_avg_win | 31.3935 |
| net_avg_loss | -59.5414 |
| avg_hold_time_bars | 5.7940 |
| exposure | 0.1618 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
