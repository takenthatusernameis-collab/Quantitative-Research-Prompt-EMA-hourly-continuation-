# EMA Hourly Continuation — DRIFT/USDT P20_144

**Symbol:** DRIFT/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 210 |
| net_profit_factor | 0.6794 |
| net_win_rate | 0.4905 |
| gross_profit_factor | 0.9831 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -2.3317 |
| sortino_ratio | -0.6384 |
| max_drawdown | 0.4318 |
| cagr | -0.2677 |
| net_avg_win | 71.4810 |
| net_avg_loss | -101.2779 |
| avg_hold_time_bars | 33.7667 |
| exposure | 0.5909 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
