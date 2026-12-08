# EMA Hourly Continuation — WELL/USDT P12_89

**Symbol:** WELL/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 387 |
| net_profit_factor | 0.6063 |
| net_win_rate | 0.4651 |
| gross_profit_factor | 0.9120 |
| gross_win_rate | 0.4755 |
| sharpe_ratio | -4.2803 |
| sortino_ratio | -1.6035 |
| max_drawdown | 0.6516 |
| cagr | -0.5367 |
| net_avg_win | 55.7326 |
| net_avg_loss | -79.9308 |
| avg_hold_time_bars | 16.5426 |
| exposure | 0.5335 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
