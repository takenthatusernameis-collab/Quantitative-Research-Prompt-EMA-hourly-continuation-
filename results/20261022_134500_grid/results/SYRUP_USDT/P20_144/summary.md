# EMA Hourly Continuation — SYRUP/USDT P20_144

**Symbol:** SYRUP/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 206 |
| net_profit_factor | 0.8228 |
| net_win_rate | 0.5146 |
| gross_profit_factor | 1.0583 |
| gross_win_rate | 0.5146 |
| sharpe_ratio | -1.1753 |
| sortino_ratio | -0.3250 |
| max_drawdown | 0.2901 |
| cagr | -0.1417 |
| net_avg_win | 83.3571 |
| net_avg_loss | -107.3827 |
| avg_hold_time_bars | 38.2039 |
| exposure | 0.6505 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
