# EMA Hourly Continuation — ACS/USDT P12_200

**Symbol:** ACS/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 373 |
| net_profit_factor | 0.3620 |
| net_win_rate | 0.3485 |
| gross_profit_factor | 0.5191 |
| gross_win_rate | 0.3566 |
| sharpe_ratio | -7.7216 |
| sortino_ratio | -2.8256 |
| max_drawdown | 0.8461 |
| cagr | -0.7421 |
| net_avg_win | 36.9368 |
| net_avg_loss | -54.5801 |
| avg_hold_time_bars | 21.6005 |
| exposure | 0.6659 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
