# EMA Hourly Continuation — BANANA/USDT P20_55

**Symbol:** BANANA/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 518 |
| net_profit_factor | 0.5261 |
| net_win_rate | 0.4556 |
| gross_profit_factor | 0.9579 |
| gross_win_rate | 0.4788 |
| sharpe_ratio | -6.6109 |
| sortino_ratio | -2.8612 |
| max_drawdown | 0.8561 |
| cagr | -0.7501 |
| net_avg_win | 40.1137 |
| net_avg_loss | -63.8056 |
| avg_hold_time_bars | 6.2973 |
| exposure | 0.2697 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
