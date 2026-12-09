# EMA Hourly Continuation — AVAIL/USDT P21_144

**Symbol:** AVAIL/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 304 |
| net_profit_factor | 0.4349 |
| net_win_rate | 0.3947 |
| gross_profit_factor | 0.6435 |
| gross_win_rate | 0.4046 |
| sharpe_ratio | -5.5339 |
| sortino_ratio | -1.8330 |
| max_drawdown | 0.7192 |
| cagr | -0.5822 |
| net_avg_win | 44.7361 |
| net_avg_loss | -67.0806 |
| avg_hold_time_bars | 20.7401 |
| exposure | 0.5254 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
