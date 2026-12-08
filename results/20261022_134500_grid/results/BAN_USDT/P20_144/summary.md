# EMA Hourly Continuation — BAN/USDT P20_144

**Symbol:** BAN/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 316 |
| net_profit_factor | 0.4709 |
| net_win_rate | 0.4177 |
| gross_profit_factor | 0.7529 |
| gross_win_rate | 0.4367 |
| sharpe_ratio | -5.5664 |
| sortino_ratio | -1.8836 |
| max_drawdown | 0.7403 |
| cagr | -0.5963 |
| net_avg_win | 47.9517 |
| net_avg_loss | -73.0577 |
| avg_hold_time_bars | 20.4367 |
| exposure | 0.5382 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
