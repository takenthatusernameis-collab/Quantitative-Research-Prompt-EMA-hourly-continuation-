# EMA Hourly Continuation — SYRUP/USDT P12_21

**Symbol:** SYRUP/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 797 |
| net_profit_factor | 0.3346 |
| net_win_rate | 0.4065 |
| gross_profit_factor | 0.7922 |
| gross_win_rate | 0.4417 |
| sharpe_ratio | -12.2614 |
| sortino_ratio | -6.6464 |
| max_drawdown | 0.9903 |
| cagr | -0.9647 |
| net_avg_win | 15.3698 |
| net_avg_loss | -31.4608 |
| avg_hold_time_bars | 2.8821 |
| exposure | 0.1899 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
