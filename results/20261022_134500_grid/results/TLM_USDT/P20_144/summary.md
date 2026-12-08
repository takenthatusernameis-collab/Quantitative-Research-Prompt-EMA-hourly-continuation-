# EMA Hourly Continuation — TLM/USDT P20_144

**Symbol:** TLM/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 353 |
| net_profit_factor | 0.5188 |
| net_win_rate | 0.4391 |
| gross_profit_factor | 0.7833 |
| gross_win_rate | 0.4504 |
| sharpe_ratio | -4.7990 |
| sortino_ratio | -1.7029 |
| max_drawdown | 0.6879 |
| cagr | -0.5582 |
| net_avg_win | 47.0409 |
| net_avg_loss | -70.9843 |
| avg_hold_time_bars | 15.8555 |
| exposure | 0.4626 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
