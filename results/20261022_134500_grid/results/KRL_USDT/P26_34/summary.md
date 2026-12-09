# EMA Hourly Continuation — KRL/USDT P26_34

**Symbol:** KRL/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 278 |
| net_profit_factor | 0.0731 |
| net_win_rate | 0.1655 |
| gross_profit_factor | 0.5521 |
| gross_win_rate | 0.3489 |
| sharpe_ratio | -14.4177 |
| sortino_ratio | -5.6300 |
| max_drawdown | 0.9862 |
| cagr | -0.9562 |
| net_avg_win | 16.9206 |
| net_avg_loss | -45.8652 |
| avg_hold_time_bars | 8.1835 |
| exposure | 0.1896 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
