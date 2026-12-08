# EMA Hourly Continuation — BANANA/USDT P12_21

**Symbol:** BANANA/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 741 |
| net_profit_factor | 0.3194 |
| net_win_rate | 0.3954 |
| gross_profit_factor | 0.7665 |
| gross_win_rate | 0.4413 |
| sharpe_ratio | -12.9148 |
| sortino_ratio | -6.7765 |
| max_drawdown | 0.9921 |
| cagr | -0.9699 |
| net_avg_win | 15.8912 |
| net_avg_loss | -32.5374 |
| avg_hold_time_bars | 3.3522 |
| exposure | 0.2053 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
