# EMA Hourly Continuation — TLOS/USDT P26_34

**Symbol:** TLOS/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 415 |
| net_profit_factor | 0.2318 |
| net_win_rate | 0.3157 |
| gross_profit_factor | 0.9275 |
| gross_win_rate | 0.3952 |
| sharpe_ratio | -13.7467 |
| sortino_ratio | -5.7693 |
| max_drawdown | 0.9888 |
| cagr | -0.9623 |
| net_avg_win | 22.7809 |
| net_avg_loss | -45.3247 |
| avg_hold_time_bars | 2.9301 |
| exposure | 0.1013 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
