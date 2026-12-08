# EMA Hourly Continuation — SUPRA/USDT P20_100

**Symbol:** SUPRA/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 545 |
| net_profit_factor | 0.5703 |
| net_win_rate | 0.4202 |
| gross_profit_factor | 0.7728 |
| gross_win_rate | 0.4202 |
| sharpe_ratio | -6.2210 |
| sortino_ratio | -2.7686 |
| max_drawdown | 0.8447 |
| cagr | -0.7286 |
| net_avg_win | 48.2407 |
| net_avg_loss | -61.3014 |
| avg_hold_time_bars | 7.6367 |
| exposure | 0.3468 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
