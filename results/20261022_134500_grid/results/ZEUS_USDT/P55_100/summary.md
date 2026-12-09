# EMA Hourly Continuation — ZEUS/USDT P55_100

**Symbol:** ZEUS/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 514 |
| net_profit_factor | 0.4636 |
| net_win_rate | 0.3346 |
| gross_profit_factor | 0.7031 |
| gross_win_rate | 0.3405 |
| sharpe_ratio | -10.1766 |
| sortino_ratio | -4.4140 |
| max_drawdown | 0.9535 |
| cagr | -0.8830 |
| net_avg_win | 47.5825 |
| net_avg_loss | -51.6219 |
| avg_hold_time_bars | 3.8872 |
| exposure | 0.1665 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
