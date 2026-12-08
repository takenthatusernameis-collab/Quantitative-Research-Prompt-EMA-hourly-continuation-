# EMA Hourly Continuation — PONKE/USDT P8_55

**Symbol:** PONKE/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 699 |
| net_profit_factor | 0.4960 |
| net_win_rate | 0.3848 |
| gross_profit_factor | 0.8054 |
| gross_win_rate | 0.3948 |
| sharpe_ratio | -9.7616 |
| sortino_ratio | -4.8655 |
| max_drawdown | 0.9641 |
| cagr | -0.9073 |
| net_avg_win | 35.2187 |
| net_avg_loss | -44.4163 |
| avg_hold_time_bars | 8.4163 |
| exposure | 0.4863 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
