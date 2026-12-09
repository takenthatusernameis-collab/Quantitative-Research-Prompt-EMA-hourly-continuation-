# EMA Hourly Continuation — DENT/USDT P50_144

**Symbol:** DENT/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 432 |
| net_profit_factor | 0.4365 |
| net_win_rate | 0.3634 |
| gross_profit_factor | 0.6420 |
| gross_win_rate | 0.3681 |
| sharpe_ratio | -7.8790 |
| sortino_ratio | -3.1262 |
| max_drawdown | 0.8749 |
| cagr | -0.7730 |
| net_avg_win | 42.8651 |
| net_avg_loss | -56.0653 |
| avg_hold_time_bars | 9.3079 |
| exposure | 0.3351 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
