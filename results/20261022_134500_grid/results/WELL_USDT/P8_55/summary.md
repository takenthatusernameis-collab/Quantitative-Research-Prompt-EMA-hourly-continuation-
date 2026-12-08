# EMA Hourly Continuation — WELL/USDT P8_55

**Symbol:** WELL/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 524 |
| net_profit_factor | 0.5312 |
| net_win_rate | 0.4389 |
| gross_profit_factor | 0.8535 |
| gross_win_rate | 0.4504 |
| sharpe_ratio | -6.4618 |
| sortino_ratio | -2.7942 |
| max_drawdown | 0.8488 |
| cagr | -0.7442 |
| net_avg_win | 41.6510 |
| net_avg_loss | -61.3431 |
| avg_hold_time_bars | 11.8263 |
| exposure | 0.5164 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
