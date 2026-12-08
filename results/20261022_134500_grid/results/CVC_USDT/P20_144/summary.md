# EMA Hourly Continuation — CVC/USDT P20_144

**Symbol:** CVC/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 233 |
| net_profit_factor | 0.5711 |
| net_win_rate | 0.4764 |
| gross_profit_factor | 0.8836 |
| gross_win_rate | 0.4807 |
| sharpe_ratio | -3.2381 |
| sortino_ratio | -0.9380 |
| max_drawdown | 0.4880 |
| cagr | -0.3647 |
| net_avg_win | 55.5162 |
| net_avg_loss | -88.4418 |
| avg_hold_time_bars | 27.7382 |
| exposure | 0.5386 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
