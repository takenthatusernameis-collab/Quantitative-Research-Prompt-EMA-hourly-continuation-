# EMA Hourly Continuation — GODS/USDT P8_89

**Symbol:** GODS/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 393 |
| net_profit_factor | 0.5116 |
| net_win_rate | 0.4529 |
| gross_profit_factor | 0.8126 |
| gross_win_rate | 0.4682 |
| sharpe_ratio | -4.9955 |
| sortino_ratio | -1.8806 |
| max_drawdown | 0.7168 |
| cagr | -0.5951 |
| net_avg_win | 41.7958 |
| net_avg_loss | -67.6326 |
| avg_hold_time_bars | 16.8219 |
| exposure | 0.5509 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
