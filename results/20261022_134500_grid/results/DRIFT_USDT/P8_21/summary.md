# EMA Hourly Continuation — DRIFT/USDT P8_21

**Symbol:** DRIFT/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 821 |
| net_profit_factor | 0.5182 |
| net_win_rate | 0.4507 |
| gross_profit_factor | 0.9209 |
| gross_win_rate | 0.4629 |
| sharpe_ratio | -8.9476 |
| sortino_ratio | -4.9109 |
| max_drawdown | 0.9641 |
| cagr | -0.9079 |
| net_avg_win | 27.9607 |
| net_avg_loss | -44.2665 |
| avg_hold_time_bars | 3.7186 |
| exposure | 0.2544 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
