# EMA Hourly Continuation — TLM/USDT P21_26

**Symbol:** TLM/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 627 |
| net_profit_factor | 0.2114 |
| net_win_rate | 0.3285 |
| gross_profit_factor | 0.5872 |
| gross_win_rate | 0.4003 |
| sharpe_ratio | -14.4946 |
| sortino_ratio | -7.0975 |
| max_drawdown | 0.9946 |
| cagr | -0.9765 |
| net_avg_win | 12.9389 |
| net_avg_loss | -29.9502 |
| avg_hold_time_bars | 2.4003 |
| exposure | 0.1244 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
