# EMA Hourly Continuation — COQ/USDT P12_144

**Symbol:** COQ/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 345 |
| net_profit_factor | 0.5816 |
| net_win_rate | 0.4203 |
| gross_profit_factor | 0.7589 |
| gross_win_rate | 0.4203 |
| sharpe_ratio | -4.6553 |
| sortino_ratio | -1.6461 |
| max_drawdown | 0.6793 |
| cagr | -0.5407 |
| net_avg_win | 62.8456 |
| net_avg_loss | -78.3396 |
| avg_hold_time_bars | 22.5971 |
| exposure | 0.6497 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
