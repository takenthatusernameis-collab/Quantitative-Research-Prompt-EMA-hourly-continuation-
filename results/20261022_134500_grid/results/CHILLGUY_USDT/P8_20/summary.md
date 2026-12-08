# EMA Hourly Continuation — CHILLGUY/USDT P8_20

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 891 |
| net_profit_factor | 0.4623 |
| net_win_rate | 0.4489 |
| gross_profit_factor | 0.8176 |
| gross_win_rate | 0.4680 |
| sharpe_ratio | -9.3507 |
| sortino_ratio | -5.3532 |
| max_drawdown | 0.9722 |
| cagr | -0.9237 |
| net_avg_win | 20.8581 |
| net_avg_loss | -36.7589 |
| avg_hold_time_bars | 3.1448 |
| exposure | 0.2335 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
