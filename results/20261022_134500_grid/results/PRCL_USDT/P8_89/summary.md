# EMA Hourly Continuation — PRCL/USDT P8_89

**Symbol:** PRCL/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 581 |
| net_profit_factor | 0.5075 |
| net_win_rate | 0.4131 |
| gross_profit_factor | 0.7627 |
| gross_win_rate | 0.4251 |
| sharpe_ratio | -7.5299 |
| sortino_ratio | -3.4364 |
| max_drawdown | 0.9026 |
| cagr | -0.8079 |
| net_avg_win | 38.5332 |
| net_avg_loss | -53.4410 |
| avg_hold_time_bars | 11.3494 |
| exposure | 0.5450 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
