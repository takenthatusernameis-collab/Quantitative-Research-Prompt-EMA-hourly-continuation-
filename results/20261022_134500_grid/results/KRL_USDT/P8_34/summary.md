# EMA Hourly Continuation — KRL/USDT P8_34

**Symbol:** KRL/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 351 |
| net_profit_factor | 0.2663 |
| net_win_rate | 0.3875 |
| gross_profit_factor | 1.0238 |
| gross_win_rate | 0.4872 |
| sharpe_ratio | -10.3229 |
| sortino_ratio | -3.8394 |
| max_drawdown | 0.9426 |
| cagr | -0.8758 |
| net_avg_win | 25.1498 |
| net_avg_loss | -59.7498 |
| avg_hold_time_bars | 15.7293 |
| exposure | 0.4601 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
