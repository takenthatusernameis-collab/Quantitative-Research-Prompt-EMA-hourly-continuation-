# EMA Hourly Continuation — ESE/USDT P21_144

**Symbol:** ESE/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 414 |
| net_profit_factor | 0.6936 |
| net_win_rate | 0.4758 |
| gross_profit_factor | 0.8926 |
| gross_win_rate | 0.4783 |
| sharpe_ratio | -2.1713 |
| sortino_ratio | -0.6250 |
| max_drawdown | 0.5882 |
| cagr | -0.2548 |
| net_avg_win | 59.9999 |
| net_avg_loss | -78.5360 |
| avg_hold_time_bars | 31.8309 |
| exposure | 0.5990 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
