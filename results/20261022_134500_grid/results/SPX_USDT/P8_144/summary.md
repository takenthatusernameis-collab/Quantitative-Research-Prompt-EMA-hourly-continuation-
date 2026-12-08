# EMA Hourly Continuation — SPX/USDT P8_144

**Symbol:** SPX/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 246 |
| net_profit_factor | 0.6037 |
| net_win_rate | 0.4512 |
| gross_profit_factor | 0.8212 |
| gross_win_rate | 0.4512 |
| sharpe_ratio | -3.3990 |
| sortino_ratio | -1.0099 |
| max_drawdown | 0.4996 |
| cagr | -0.3854 |
| net_avg_win | 67.1597 |
| net_avg_loss | -91.4752 |
| avg_hold_time_bars | 37.1870 |
| exposure | 0.7561 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
