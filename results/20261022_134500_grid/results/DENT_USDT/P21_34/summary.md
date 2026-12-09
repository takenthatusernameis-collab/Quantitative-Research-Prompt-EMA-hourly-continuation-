# EMA Hourly Continuation — DENT/USDT P21_34

**Symbol:** DENT/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 769 |
| net_profit_factor | 0.2847 |
| net_win_rate | 0.2926 |
| gross_profit_factor | 0.5919 |
| gross_win_rate | 0.3082 |
| sharpe_ratio | -15.5383 |
| sortino_ratio | -8.2983 |
| max_drawdown | 0.9968 |
| cagr | -0.9846 |
| net_avg_win | 17.6328 |
| net_avg_loss | -25.6149 |
| avg_hold_time_bars | 3.0611 |
| exposure | 0.1962 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
