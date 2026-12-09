# EMA Hourly Continuation — ALEPH/USDT P12_200

**Symbol:** ALEPH/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 292 |
| net_profit_factor | 0.5333 |
| net_win_rate | 0.4418 |
| gross_profit_factor | 0.7976 |
| gross_win_rate | 0.4658 |
| sharpe_ratio | -3.8880 |
| sortino_ratio | -1.2583 |
| max_drawdown | 0.5919 |
| cagr | -0.4531 |
| net_avg_win | 49.8288 |
| net_avg_loss | -73.9426 |
| avg_hold_time_bars | 23.6610 |
| exposure | 0.5757 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
