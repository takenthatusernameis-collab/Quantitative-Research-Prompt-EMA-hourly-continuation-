# EMA Hourly Continuation — DAO/USDT P8_100

**Symbol:** DAO/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 616 |
| net_profit_factor | 0.2622 |
| net_win_rate | 0.3198 |
| gross_profit_factor | 0.4734 |
| gross_win_rate | 0.3295 |
| sharpe_ratio | -12.2253 |
| sortino_ratio | -5.7999 |
| max_drawdown | 0.9821 |
| cagr | -0.9453 |
| net_avg_win | 17.6996 |
| net_avg_loss | -31.7420 |
| avg_hold_time_bars | 11.7305 |
| exposure | 0.6022 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
