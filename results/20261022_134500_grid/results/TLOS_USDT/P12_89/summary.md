# EMA Hourly Continuation — TLOS/USDT P12_89

**Symbol:** TLOS/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 265 |
| net_profit_factor | 0.5421 |
| net_win_rate | 0.4604 |
| gross_profit_factor | 0.9304 |
| gross_win_rate | 0.4792 |
| sharpe_ratio | -4.2795 |
| sortino_ratio | -1.3146 |
| max_drawdown | 0.6117 |
| cagr | -0.4806 |
| net_avg_win | 57.4676 |
| net_avg_loss | -90.4480 |
| avg_hold_time_bars | 24.2189 |
| exposure | 0.5348 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
