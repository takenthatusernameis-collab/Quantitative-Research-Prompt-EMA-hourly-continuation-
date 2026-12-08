# EMA Hourly Continuation — PONKE/USDT P89_100

**Symbol:** PONKE/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 432 |
| net_profit_factor | 0.3378 |
| net_win_rate | 0.3611 |
| gross_profit_factor | 0.8382 |
| gross_win_rate | 0.3935 |
| sharpe_ratio | -10.6226 |
| sortino_ratio | -4.2502 |
| max_drawdown | 0.9535 |
| cagr | -0.8916 |
| net_avg_win | 31.1790 |
| net_avg_loss | -52.1693 |
| avg_hold_time_bars | 2.5602 |
| exposure | 0.0914 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
