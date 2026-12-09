# EMA Hourly Continuation — DENT/USDT P144_200

**Symbol:** DENT/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 275 |
| net_profit_factor | 0.3987 |
| net_win_rate | 0.3673 |
| gross_profit_factor | 0.6486 |
| gross_win_rate | 0.3745 |
| sharpe_ratio | -6.5618 |
| sortino_ratio | -2.0744 |
| max_drawdown | 0.7598 |
| cagr | -0.6368 |
| net_avg_win | 49.2585 |
| net_avg_loss | -71.7102 |
| avg_hold_time_bars | 11.0836 |
| exposure | 0.2540 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
