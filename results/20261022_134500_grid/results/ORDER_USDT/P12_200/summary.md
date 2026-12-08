# EMA Hourly Continuation — ORDER/USDT P12_200

**Symbol:** ORDER/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 229 |
| net_profit_factor | 0.6691 |
| net_win_rate | 0.4760 |
| gross_profit_factor | 0.9487 |
| gross_win_rate | 0.4847 |
| sharpe_ratio | -2.5825 |
| sortino_ratio | -0.7388 |
| max_drawdown | 0.4103 |
| cagr | -0.3014 |
| net_avg_win | 72.0140 |
| net_avg_loss | -97.7617 |
| avg_hold_time_bars | 37.1310 |
| exposure | 0.7086 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
