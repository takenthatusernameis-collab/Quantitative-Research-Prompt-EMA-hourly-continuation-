# EMA Hourly Continuation — GOAT/USDT P8_89

**Symbol:** GOAT/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 377 |
| net_profit_factor | 0.5776 |
| net_win_rate | 0.4721 |
| gross_profit_factor | 0.8632 |
| gross_win_rate | 0.4775 |
| sharpe_ratio | -4.0521 |
| sortino_ratio | -1.4957 |
| max_drawdown | 0.6547 |
| cagr | -0.5079 |
| net_avg_win | 47.9698 |
| net_avg_loss | -74.2876 |
| avg_hold_time_bars | 20.5172 |
| exposure | 0.6393 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
