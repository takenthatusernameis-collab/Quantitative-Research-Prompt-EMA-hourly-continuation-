# EMA Hourly Continuation — SPX/USDT P26_100

**Symbol:** SPX/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 373 |
| net_profit_factor | 0.6703 |
| net_win_rate | 0.4772 |
| gross_profit_factor | 0.9695 |
| gross_win_rate | 0.4826 |
| sharpe_ratio | -3.7312 |
| sortino_ratio | -1.3647 |
| max_drawdown | 0.6032 |
| cagr | -0.4801 |
| net_avg_win | 67.9223 |
| net_avg_loss | -92.5039 |
| avg_hold_time_bars | 10.6783 |
| exposure | 0.3292 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
