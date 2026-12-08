# EMA Hourly Continuation — QTUM/USDT P89_144

**Symbol:** QTUM/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 232 |
| net_profit_factor | 0.3698 |
| net_win_rate | 0.3922 |
| gross_profit_factor | 0.7332 |
| gross_win_rate | 0.4310 |
| sharpe_ratio | -5.9191 |
| sortino_ratio | -1.7329 |
| max_drawdown | 0.6877 |
| cagr | -0.5704 |
| net_avg_win | 44.2108 |
| net_avg_loss | -77.1611 |
| avg_hold_time_bars | 7.8621 |
| exposure | 0.1520 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
