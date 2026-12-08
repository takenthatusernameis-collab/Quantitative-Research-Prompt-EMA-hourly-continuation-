# EMA Hourly Continuation — SYRUP/USDT P26_34

**Symbol:** SYRUP/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 580 |
| net_profit_factor | 0.3509 |
| net_win_rate | 0.4121 |
| gross_profit_factor | 0.8102 |
| gross_win_rate | 0.4414 |
| sharpe_ratio | -10.8179 |
| sortino_ratio | -4.9847 |
| max_drawdown | 0.9732 |
| cagr | -0.9264 |
| net_avg_win | 22.0039 |
| net_avg_loss | -43.9488 |
| avg_hold_time_bars | 2.3931 |
| exposure | 0.1147 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
