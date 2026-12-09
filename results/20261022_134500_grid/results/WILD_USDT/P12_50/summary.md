# EMA Hourly Continuation — WILD/USDT P12_50

**Symbol:** WILD/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 482 |
| net_profit_factor | 0.5280 |
| net_win_rate | 0.4232 |
| gross_profit_factor | 0.8238 |
| gross_win_rate | 0.4315 |
| sharpe_ratio | -6.4056 |
| sortino_ratio | -2.6735 |
| max_drawdown | 0.8319 |
| cagr | -0.7208 |
| net_avg_win | 45.2872 |
| net_avg_loss | -62.9366 |
| avg_hold_time_bars | 11.4772 |
| exposure | 0.4610 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
