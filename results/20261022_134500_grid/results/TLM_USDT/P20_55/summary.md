# EMA Hourly Continuation — TLM/USDT P20_55

**Symbol:** TLM/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 542 |
| net_profit_factor | 0.3965 |
| net_win_rate | 0.4133 |
| gross_profit_factor | 0.7407 |
| gross_win_rate | 0.4410 |
| sharpe_ratio | -8.3372 |
| sortino_ratio | -3.6521 |
| max_drawdown | 0.9241 |
| cagr | -0.8395 |
| net_avg_win | 26.9919 |
| net_avg_loss | -47.9465 |
| avg_hold_time_bars | 5.3856 |
| exposure | 0.2413 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
