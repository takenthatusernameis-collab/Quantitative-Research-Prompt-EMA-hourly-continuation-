# EMA Hourly Continuation — NAKA/USDT P55_144

**Symbol:** NAKA/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 234 |
| net_profit_factor | 0.6132 |
| net_win_rate | 0.4658 |
| gross_profit_factor | 1.0532 |
| gross_win_rate | 0.5043 |
| sharpe_ratio | -3.4860 |
| sortino_ratio | -1.0036 |
| max_drawdown | 0.5502 |
| cagr | -0.3924 |
| net_avg_win | 71.9419 |
| net_avg_loss | -102.2998 |
| avg_hold_time_bars | 13.9274 |
| exposure | 0.2716 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
