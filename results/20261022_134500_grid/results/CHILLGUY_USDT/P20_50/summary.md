# EMA Hourly Continuation — CHILLGUY/USDT P20_50

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 539 |
| net_profit_factor | 0.5223 |
| net_win_rate | 0.4453 |
| gross_profit_factor | 0.8576 |
| gross_win_rate | 0.4620 |
| sharpe_ratio | -6.4954 |
| sortino_ratio | -2.8753 |
| max_drawdown | 0.8586 |
| cagr | -0.7498 |
| net_avg_win | 38.7314 |
| net_avg_loss | -59.5199 |
| avg_hold_time_bars | 4.9332 |
| exposure | 0.2216 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
