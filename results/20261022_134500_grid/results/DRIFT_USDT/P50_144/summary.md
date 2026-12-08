# EMA Hourly Continuation — DRIFT/USDT P50_144

**Symbol:** DRIFT/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 246 |
| net_profit_factor | 0.6136 |
| net_win_rate | 0.4553 |
| gross_profit_factor | 0.8740 |
| gross_win_rate | 0.4675 |
| sharpe_ratio | -3.2572 |
| sortino_ratio | -0.9819 |
| max_drawdown | 0.4903 |
| cagr | -0.3672 |
| net_avg_win | 66.0211 |
| net_avg_loss | -89.9336 |
| avg_hold_time_bars | 15.8618 |
| exposure | 0.3252 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
