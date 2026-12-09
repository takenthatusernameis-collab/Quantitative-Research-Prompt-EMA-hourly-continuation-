# EMA Hourly Continuation — POLS/USDT P12_100

**Symbol:** POLS/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 516 |
| net_profit_factor | 0.3727 |
| net_win_rate | 0.3430 |
| gross_profit_factor | 0.5908 |
| gross_win_rate | 0.3566 |
| sharpe_ratio | -9.6217 |
| sortino_ratio | -4.1660 |
| max_drawdown | 0.9420 |
| cagr | -0.8635 |
| net_avg_win | 31.3709 |
| net_avg_loss | -43.9498 |
| avg_hold_time_bars | 12.9341 |
| exposure | 0.5562 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
