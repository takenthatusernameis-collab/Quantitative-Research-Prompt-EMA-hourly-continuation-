# EMA Hourly Continuation — POLS/USDT P89_100

**Symbol:** POLS/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 462 |
| net_profit_factor | 0.1709 |
| net_win_rate | 0.2749 |
| gross_profit_factor | 0.4542 |
| gross_win_rate | 0.3160 |
| sharpe_ratio | -13.6203 |
| sortino_ratio | -5.7972 |
| max_drawdown | 0.9840 |
| cagr | -0.9512 |
| net_avg_win | 15.9691 |
| net_avg_loss | -35.4280 |
| avg_hold_time_bars | 3.5866 |
| exposure | 0.1381 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
