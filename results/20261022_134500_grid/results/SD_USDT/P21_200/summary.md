# EMA Hourly Continuation — SD/USDT P21_200

**Symbol:** SD/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 286 |
| net_profit_factor | 0.5476 |
| net_win_rate | 0.4336 |
| gross_profit_factor | 0.7735 |
| gross_win_rate | 0.4406 |
| sharpe_ratio | -4.0966 |
| sortino_ratio | -1.3056 |
| max_drawdown | 0.6024 |
| cagr | -0.4654 |
| net_avg_win | 56.5055 |
| net_avg_loss | -78.9790 |
| avg_hold_time_bars | 22.0280 |
| exposure | 0.5208 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
