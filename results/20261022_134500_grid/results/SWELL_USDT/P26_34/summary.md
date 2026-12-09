# EMA Hourly Continuation — SWELL/USDT P26_34

**Symbol:** SWELL/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 572 |
| net_profit_factor | 0.2451 |
| net_win_rate | 0.3374 |
| gross_profit_factor | 0.6375 |
| gross_win_rate | 0.3811 |
| sharpe_ratio | -13.0857 |
| sortino_ratio | -6.0966 |
| max_drawdown | 0.9866 |
| cagr | -0.9571 |
| net_avg_win | 16.5974 |
| net_avg_loss | -34.4837 |
| avg_hold_time_bars | 3.1626 |
| exposure | 0.1507 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
