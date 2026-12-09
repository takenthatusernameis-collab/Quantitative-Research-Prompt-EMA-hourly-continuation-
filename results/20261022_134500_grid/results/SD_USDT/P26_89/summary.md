# EMA Hourly Continuation — SD/USDT P26_89

**Symbol:** SD/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 397 |
| net_profit_factor | 0.4652 |
| net_win_rate | 0.4081 |
| gross_profit_factor | 0.7219 |
| gross_win_rate | 0.4156 |
| sharpe_ratio | -6.3512 |
| sortino_ratio | -2.3981 |
| max_drawdown | 0.8015 |
| cagr | -0.6829 |
| net_avg_win | 42.6939 |
| net_avg_loss | -63.2708 |
| avg_hold_time_bars | 9.8967 |
| exposure | 0.3248 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
