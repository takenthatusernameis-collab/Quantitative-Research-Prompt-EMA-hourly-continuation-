# EMA Hourly Continuation — MAV/USDT P12_144

**Symbol:** MAV/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 191 |
| net_profit_factor | 0.5706 |
| net_win_rate | 0.4188 |
| gross_profit_factor | 0.7586 |
| gross_win_rate | 0.4241 |
| sharpe_ratio | -3.4317 |
| sortino_ratio | -0.9003 |
| max_drawdown | 0.4457 |
| cagr | -0.3465 |
| net_avg_win | 73.7906 |
| net_avg_loss | -93.2114 |
| avg_hold_time_bars | 46.2670 |
| exposure | 0.7305 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
