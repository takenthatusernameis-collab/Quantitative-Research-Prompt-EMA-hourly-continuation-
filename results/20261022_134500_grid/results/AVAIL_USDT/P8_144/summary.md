# EMA Hourly Continuation — AVAIL/USDT P8_144

**Symbol:** AVAIL/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 343 |
| net_profit_factor | 0.3751 |
| net_win_rate | 0.3615 |
| gross_profit_factor | 0.5618 |
| gross_win_rate | 0.3703 |
| sharpe_ratio | -7.2063 |
| sortino_ratio | -2.5134 |
| max_drawdown | 0.8312 |
| cagr | -0.7103 |
| net_avg_win | 39.5393 |
| net_avg_loss | -59.6809 |
| avg_hold_time_bars | 24.1224 |
| exposure | 0.6895 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
