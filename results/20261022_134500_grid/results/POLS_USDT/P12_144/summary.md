# EMA Hourly Continuation — POLS/USDT P12_144

**Symbol:** POLS/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 392 |
| net_profit_factor | 0.3945 |
| net_win_rate | 0.3648 |
| gross_profit_factor | 0.5964 |
| gross_win_rate | 0.3673 |
| sharpe_ratio | -7.5735 |
| sortino_ratio | -2.8602 |
| max_drawdown | 0.8560 |
| cagr | -0.7450 |
| net_avg_win | 38.5590 |
| net_avg_loss | -56.1276 |
| avg_hold_time_bars | 20.6327 |
| exposure | 0.6740 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
