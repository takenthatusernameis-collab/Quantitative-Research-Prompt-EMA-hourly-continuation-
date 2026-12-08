# EMA Hourly Continuation — CHILLGUY/USDT P20_55

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 523 |
| net_profit_factor | 0.5430 |
| net_win_rate | 0.4570 |
| gross_profit_factor | 0.8650 |
| gross_win_rate | 0.4665 |
| sharpe_ratio | -5.8888 |
| sortino_ratio | -2.5552 |
| max_drawdown | 0.8217 |
| cagr | -0.7104 |
| net_avg_win | 40.6194 |
| net_avg_loss | -62.9469 |
| avg_hold_time_bars | 5.5029 |
| exposure | 0.2398 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
