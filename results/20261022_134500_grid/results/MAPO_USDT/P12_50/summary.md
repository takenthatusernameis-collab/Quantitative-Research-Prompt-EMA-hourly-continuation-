# EMA Hourly Continuation — MAPO/USDT P12_50

**Symbol:** MAPO/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 505 |
| net_profit_factor | 0.2282 |
| net_win_rate | 0.3149 |
| gross_profit_factor | 0.7739 |
| gross_win_rate | 0.3564 |
| sharpe_ratio | -14.0850 |
| sortino_ratio | -6.2732 |
| max_drawdown | 0.9925 |
| cagr | -0.9716 |
| net_avg_win | 18.4577 |
| net_avg_loss | -37.1642 |
| avg_hold_time_bars | 9.2178 |
| exposure | 0.3879 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
