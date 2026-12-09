# EMA Hourly Continuation — POLS/USDT P89_144

**Symbol:** POLS/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 408 |
| net_profit_factor | 0.2707 |
| net_win_rate | 0.3039 |
| gross_profit_factor | 0.4705 |
| gross_win_rate | 0.3137 |
| sharpe_ratio | -10.6882 |
| sortino_ratio | -4.1683 |
| max_drawdown | 0.9452 |
| cagr | -0.8748 |
| net_avg_win | 28.1907 |
| net_avg_loss | -45.4756 |
| avg_hold_time_bars | 6.1201 |
| exposure | 0.2081 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
