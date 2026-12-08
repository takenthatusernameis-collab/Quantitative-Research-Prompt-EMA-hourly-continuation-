# EMA Hourly Continuation — FORT/USDT P8_21

**Symbol:** FORT/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 669 |
| net_profit_factor | 0.2834 |
| net_win_rate | 0.3662 |
| gross_profit_factor | 0.6262 |
| gross_win_rate | 0.3901 |
| sharpe_ratio | -11.5942 |
| sortino_ratio | -5.7412 |
| max_drawdown | 0.9792 |
| cagr | -0.9390 |
| net_avg_win | 15.8031 |
| net_avg_loss | -32.2204 |
| avg_hold_time_bars | 5.1031 |
| exposure | 0.2822 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
