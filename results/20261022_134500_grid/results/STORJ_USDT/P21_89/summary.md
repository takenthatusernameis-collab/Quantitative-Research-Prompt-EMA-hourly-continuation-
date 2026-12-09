# EMA Hourly Continuation — STORJ/USDT P21_89

**Symbol:** STORJ/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 401 |
| net_profit_factor | 0.4552 |
| net_win_rate | 0.4389 |
| gross_profit_factor | 0.7734 |
| gross_win_rate | 0.4464 |
| sharpe_ratio | -5.7626 |
| sortino_ratio | -2.2049 |
| max_drawdown | 0.7816 |
| cagr | -0.6495 |
| net_avg_win | 36.1774 |
| net_avg_loss | -62.1696 |
| avg_hold_time_bars | 12.9401 |
| exposure | 0.4324 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
