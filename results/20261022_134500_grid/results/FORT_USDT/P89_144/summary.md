# EMA Hourly Continuation — FORT/USDT P89_144

**Symbol:** FORT/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 287 |
| net_profit_factor | 0.3744 |
| net_win_rate | 0.3868 |
| gross_profit_factor | 0.6676 |
| gross_win_rate | 0.4007 |
| sharpe_ratio | -6.4915 |
| sortino_ratio | -2.0988 |
| max_drawdown | 0.7582 |
| cagr | -0.6357 |
| net_avg_win | 40.5510 |
| net_avg_loss | -68.3008 |
| avg_hold_time_bars | 7.0767 |
| exposure | 0.1679 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
