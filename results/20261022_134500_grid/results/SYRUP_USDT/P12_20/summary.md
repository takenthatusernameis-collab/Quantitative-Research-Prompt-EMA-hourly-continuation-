# EMA Hourly Continuation — SYRUP/USDT P12_20

**Symbol:** SYRUP/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 805 |
| net_profit_factor | 0.3232 |
| net_win_rate | 0.4012 |
| gross_profit_factor | 0.7815 |
| gross_win_rate | 0.4410 |
| sharpe_ratio | -12.7205 |
| sortino_ratio | -6.9412 |
| max_drawdown | 0.9924 |
| cagr | -0.9700 |
| net_avg_win | 14.6690 |
| net_avg_loss | -30.4135 |
| avg_hold_time_bars | 2.6373 |
| exposure | 0.1755 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
