# EMA Hourly Continuation — POLS/USDT P50_89

**Symbol:** POLS/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 487 |
| net_profit_factor | 0.3271 |
| net_win_rate | 0.3265 |
| gross_profit_factor | 0.6297 |
| gross_win_rate | 0.3450 |
| sharpe_ratio | -11.1313 |
| sortino_ratio | -4.7230 |
| max_drawdown | 0.9603 |
| cagr | -0.9042 |
| net_avg_win | 29.3368 |
| net_avg_loss | -43.4827 |
| avg_hold_time_bars | 5.2074 |
| exposure | 0.2113 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
