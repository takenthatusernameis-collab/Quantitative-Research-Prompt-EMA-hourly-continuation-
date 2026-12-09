# EMA Hourly Continuation — OVR/USDT P20_21

**Symbol:** OVR/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 444 |
| net_profit_factor | 0.0687 |
| net_win_rate | 0.2207 |
| gross_profit_factor | 0.3412 |
| gross_win_rate | 0.3176 |
| sharpe_ratio | -17.1670 |
| sortino_ratio | -8.0252 |
| max_drawdown | 0.9983 |
| cagr | -0.9906 |
| net_avg_win | 7.5173 |
| net_avg_loss | -30.9823 |
| avg_hold_time_bars | 3.0293 |
| exposure | 0.1121 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
