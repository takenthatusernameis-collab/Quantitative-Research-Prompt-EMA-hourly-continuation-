# EMA Hourly Continuation — DMTR/USDT P34_100

**Symbol:** DMTR/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 291 |
| net_profit_factor | 0.5347 |
| net_win_rate | 0.4605 |
| gross_profit_factor | 0.8433 |
| gross_win_rate | 0.4639 |
| sharpe_ratio | -4.2566 |
| sortino_ratio | -1.3742 |
| max_drawdown | 0.6179 |
| cagr | -0.4912 |
| net_avg_win | 51.7754 |
| net_avg_loss | -82.6435 |
| avg_hold_time_bars | 9.3093 |
| exposure | 0.2258 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
