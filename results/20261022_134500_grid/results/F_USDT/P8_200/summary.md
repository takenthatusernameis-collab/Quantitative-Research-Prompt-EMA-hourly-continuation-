# EMA Hourly Continuation — F/USDT P8_200

**Symbol:** F/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 254 |
| net_profit_factor | 0.7562 |
| net_win_rate | 0.4961 |
| gross_profit_factor | 1.0287 |
| gross_win_rate | 0.5039 |
| sharpe_ratio | -1.9494 |
| sortino_ratio | -0.6001 |
| max_drawdown | 0.3833 |
| cagr | -0.2425 |
| net_avg_win | 77.8785 |
| net_avg_loss | -101.3834 |
| avg_hold_time_bars | 36.0906 |
| exposure | 0.7639 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
