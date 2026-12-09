# EMA Hourly Continuation — MAPO/USDT P8_200

**Symbol:** MAPO/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 232 |
| net_profit_factor | 0.4249 |
| net_win_rate | 0.4052 |
| gross_profit_factor | 0.7761 |
| gross_win_rate | 0.4353 |
| sharpe_ratio | -5.2804 |
| sortino_ratio | -1.5208 |
| max_drawdown | 0.6759 |
| cagr | -0.5313 |
| net_avg_win | 50.7661 |
| net_avg_loss | -81.3760 |
| avg_hold_time_bars | 39.3922 |
| exposure | 0.7616 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
