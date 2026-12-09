# EMA Hourly Continuation — COQ/USDT P21_200

**Symbol:** COQ/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 268 |
| net_profit_factor | 0.6335 |
| net_win_rate | 0.4403 |
| gross_profit_factor | 0.8218 |
| gross_win_rate | 0.4440 |
| sharpe_ratio | -3.4588 |
| sortino_ratio | -1.0742 |
| max_drawdown | 0.5535 |
| cagr | -0.4018 |
| net_avg_win | 74.0273 |
| net_avg_loss | -91.9195 |
| avg_hold_time_bars | 24.6530 |
| exposure | 0.5506 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
