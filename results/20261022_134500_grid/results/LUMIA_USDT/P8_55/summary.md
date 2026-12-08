# EMA Hourly Continuation — LUMIA/USDT P8_55

**Symbol:** LUMIA/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 423 |
| net_profit_factor | 0.7051 |
| net_win_rate | 0.5083 |
| gross_profit_factor | 1.0395 |
| gross_win_rate | 0.5154 |
| sharpe_ratio | -2.7169 |
| sortino_ratio | -1.0723 |
| max_drawdown | 0.5421 |
| cagr | -0.3932 |
| net_avg_win | 55.4373 |
| net_avg_loss | -81.2639 |
| avg_hold_time_bars | 17.3026 |
| exposure | 0.6049 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
