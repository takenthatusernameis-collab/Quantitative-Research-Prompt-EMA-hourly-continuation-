# EMA Hourly Continuation — SUPRA/USDT P26_100

**Symbol:** SUPRA/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 502 |
| net_profit_factor | 0.5502 |
| net_win_rate | 0.4303 |
| gross_profit_factor | 0.7625 |
| gross_win_rate | 0.4303 |
| sharpe_ratio | -5.8180 |
| sortino_ratio | -2.4700 |
| max_drawdown | 0.8089 |
| cagr | -0.6949 |
| net_avg_win | 45.4902 |
| net_avg_loss | -62.4434 |
| avg_hold_time_bars | 6.5538 |
| exposure | 0.2742 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
