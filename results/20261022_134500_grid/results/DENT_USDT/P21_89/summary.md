# EMA Hourly Continuation — DENT/USDT P21_89

**Symbol:** DENT/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 597 |
| net_profit_factor | 0.4192 |
| net_win_rate | 0.3652 |
| gross_profit_factor | 0.6336 |
| gross_win_rate | 0.3719 |
| sharpe_ratio | -9.1305 |
| sortino_ratio | -4.2455 |
| max_drawdown | 0.9383 |
| cagr | -0.8683 |
| net_avg_win | 31.0469 |
| net_avg_loss | -42.6014 |
| avg_hold_time_bars | 7.5343 |
| exposure | 0.3748 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
