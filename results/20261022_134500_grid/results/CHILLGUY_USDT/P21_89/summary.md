# EMA Hourly Continuation — CHILLGUY/USDT P21_89

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 413 |
| net_profit_factor | 0.6018 |
| net_win_rate | 0.4649 |
| gross_profit_factor | 0.8737 |
| gross_win_rate | 0.4722 |
| sharpe_ratio | -4.0337 |
| sortino_ratio | -1.5645 |
| max_drawdown | 0.6498 |
| cagr | -0.5218 |
| net_avg_win | 50.0552 |
| net_avg_loss | -72.2642 |
| avg_hold_time_bars | 9.7676 |
| exposure | 0.3362 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
