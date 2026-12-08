# EMA Hourly Continuation — XAVA/USDT P20_50

**Symbol:** XAVA/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 428 |
| net_profit_factor | 0.1856 |
| net_win_rate | 0.3318 |
| gross_profit_factor | 0.6275 |
| gross_win_rate | 0.3879 |
| sharpe_ratio | -11.8064 |
| sortino_ratio | -4.7843 |
| max_drawdown | 0.9720 |
| cagr | -0.9262 |
| net_avg_win | 15.6018 |
| net_avg_loss | -41.7268 |
| avg_hold_time_bars | 8.3925 |
| exposure | 0.2993 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
