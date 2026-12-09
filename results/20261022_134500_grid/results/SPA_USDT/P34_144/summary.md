# EMA Hourly Continuation — SPA/USDT P34_144

**Symbol:** SPA/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 296 |
| net_profit_factor | 0.4687 |
| net_win_rate | 0.4358 |
| gross_profit_factor | 0.7580 |
| gross_win_rate | 0.4358 |
| sharpe_ratio | -5.1615 |
| sortino_ratio | -1.7041 |
| max_drawdown | 0.6745 |
| cagr | -0.5529 |
| net_avg_win | 45.6778 |
| net_avg_loss | -75.2849 |
| avg_hold_time_bars | 16.5135 |
| exposure | 0.4073 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
