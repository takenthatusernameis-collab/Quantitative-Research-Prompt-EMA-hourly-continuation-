# EMA Hourly Continuation — SYRUP/USDT P21_200

**Symbol:** SYRUP/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 176 |
| net_profit_factor | 0.7607 |
| net_win_rate | 0.4943 |
| gross_profit_factor | 0.9650 |
| gross_win_rate | 0.4943 |
| sharpe_ratio | -1.4523 |
| sortino_ratio | -0.3689 |
| max_drawdown | 0.2717 |
| cagr | -0.1594 |
| net_avg_win | 77.8998 |
| net_avg_loss | -100.1085 |
| avg_hold_time_bars | 47.5057 |
| exposure | 0.6910 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
