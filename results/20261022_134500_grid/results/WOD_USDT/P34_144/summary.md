# EMA Hourly Continuation — WOD/USDT P34_144

**Symbol:** WOD/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 293 |
| net_profit_factor | 0.4579 |
| net_win_rate | 0.4266 |
| gross_profit_factor | 0.7454 |
| gross_win_rate | 0.4369 |
| sharpe_ratio | -4.9547 |
| sortino_ratio | -1.6039 |
| max_drawdown | 0.6588 |
| cagr | -0.5439 |
| net_avg_win | 44.5199 |
| net_avg_loss | -72.3385 |
| avg_hold_time_bars | 15.0375 |
| exposure | 0.3672 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
