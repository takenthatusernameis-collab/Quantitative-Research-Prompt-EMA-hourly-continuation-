# EMA Hourly Continuation — GODS/USDT P34_55

**Symbol:** GODS/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 381 |
| net_profit_factor | 0.3577 |
| net_win_rate | 0.4593 |
| gross_profit_factor | 0.8994 |
| gross_win_rate | 0.5013 |
| sharpe_ratio | -7.1182 |
| sortino_ratio | -2.6542 |
| max_drawdown | 0.8427 |
| cagr | -0.7373 |
| net_avg_win | 26.7254 |
| net_avg_loss | -63.4675 |
| avg_hold_time_bars | 4.7060 |
| exposure | 0.1494 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
