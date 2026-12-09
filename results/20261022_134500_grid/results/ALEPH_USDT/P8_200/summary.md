# EMA Hourly Continuation — ALEPH/USDT P8_200

**Symbol:** ALEPH/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 318 |
| net_profit_factor | 0.5850 |
| net_win_rate | 0.4686 |
| gross_profit_factor | 0.8424 |
| gross_win_rate | 0.4748 |
| sharpe_ratio | -3.5343 |
| sortino_ratio | -1.1917 |
| max_drawdown | 0.5586 |
| cagr | -0.4368 |
| net_avg_win | 51.5216 |
| net_avg_loss | -77.6455 |
| avg_hold_time_bars | 24.4497 |
| exposure | 0.6479 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
