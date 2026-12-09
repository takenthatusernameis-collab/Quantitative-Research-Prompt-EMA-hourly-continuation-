# EMA Hourly Continuation — SD/USDT P20_200

**Symbol:** SD/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 287 |
| net_profit_factor | 0.5528 |
| net_win_rate | 0.4390 |
| gross_profit_factor | 0.7587 |
| gross_win_rate | 0.4390 |
| sharpe_ratio | -4.0519 |
| sortino_ratio | -1.2915 |
| max_drawdown | 0.5963 |
| cagr | -0.4624 |
| net_avg_win | 56.4636 |
| net_avg_loss | -79.9354 |
| avg_hold_time_bars | 22.9930 |
| exposure | 0.5455 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
