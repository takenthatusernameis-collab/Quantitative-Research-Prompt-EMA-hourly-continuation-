# EMA Hourly Continuation — VERONA/USDT P144_200

**Symbol:** VERONA/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 188 |
| net_profit_factor | 0.4802 |
| net_win_rate | 0.4574 |
| gross_profit_factor | 0.8476 |
| gross_win_rate | 0.4681 |
| sharpe_ratio | -3.7677 |
| sortino_ratio | -0.9854 |
| max_drawdown | 0.4852 |
| cagr | -0.3802 |
| net_avg_win | 51.6465 |
| net_avg_loss | -90.6741 |
| avg_hold_time_bars | 5.5532 |
| exposure | 0.0870 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
