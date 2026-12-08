# EMA Hourly Continuation — KAIA/USDT P12_20

**Symbol:** KAIA/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 798 |
| net_profit_factor | 0.2778 |
| net_win_rate | 0.3947 |
| gross_profit_factor | 0.9649 |
| gross_win_rate | 0.4561 |
| sharpe_ratio | -14.6403 |
| sortino_ratio | -8.0411 |
| max_drawdown | 0.9971 |
| cagr | -0.9854 |
| net_avg_win | 12.1737 |
| net_avg_loss | -28.5831 |
| avg_hold_time_bars | 2.7469 |
| exposure | 0.1812 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
