# EMA Hourly Continuation — AGI/USDT P50_55

**Symbol:** AGI/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 369 |
| net_profit_factor | 0.2232 |
| net_win_rate | 0.3686 |
| gross_profit_factor | 0.8166 |
| gross_win_rate | 0.4363 |
| sharpe_ratio | -9.9331 |
| sortino_ratio | -3.7204 |
| max_drawdown | 0.9303 |
| cagr | -0.8566 |
| net_avg_win | 19.6475 |
| net_avg_loss | -51.3856 |
| avg_hold_time_bars | 3.1762 |
| exposure | 0.0977 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
