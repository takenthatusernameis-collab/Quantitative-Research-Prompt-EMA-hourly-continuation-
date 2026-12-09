# EMA Hourly Continuation — WILD/USDT P12_21

**Symbol:** WILD/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 767 |
| net_profit_factor | 0.4184 |
| net_win_rate | 0.3755 |
| gross_profit_factor | 0.8309 |
| gross_win_rate | 0.3872 |
| sharpe_ratio | -12.4744 |
| sortino_ratio | -6.6032 |
| max_drawdown | 0.9905 |
| cagr | -0.9642 |
| net_avg_win | 24.7155 |
| net_avg_loss | -35.5192 |
| avg_hold_time_bars | 2.7653 |
| exposure | 0.1767 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
