# EMA Hourly Continuation — TLM/USDT P12_100

**Symbol:** TLM/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 421 |
| net_profit_factor | 0.5090 |
| net_win_rate | 0.4252 |
| gross_profit_factor | 0.7866 |
| gross_win_rate | 0.4418 |
| sharpe_ratio | -5.7475 |
| sortino_ratio | -2.2284 |
| max_drawdown | 0.7797 |
| cagr | -0.6582 |
| net_avg_win | 44.7577 |
| net_avg_loss | -65.0464 |
| avg_hold_time_bars | 15.0950 |
| exposure | 0.5253 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
