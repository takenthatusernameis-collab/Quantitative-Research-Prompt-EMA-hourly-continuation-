# EMA Hourly Continuation — CHILLGUY/USDT P34_200

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 208 |
| net_profit_factor | 0.7198 |
| net_win_rate | 0.4712 |
| gross_profit_factor | 0.9112 |
| gross_win_rate | 0.4760 |
| sharpe_ratio | -2.0569 |
| sortino_ratio | -0.5673 |
| max_drawdown | 0.3609 |
| cagr | -0.2341 |
| net_avg_win | 80.2313 |
| net_avg_loss | -99.2971 |
| avg_hold_time_bars | 29.2404 |
| exposure | 0.5068 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
