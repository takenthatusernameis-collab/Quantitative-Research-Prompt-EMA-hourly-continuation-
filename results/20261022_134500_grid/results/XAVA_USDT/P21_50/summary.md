# EMA Hourly Continuation — XAVA/USDT P21_50

**Symbol:** XAVA/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 429 |
| net_profit_factor | 0.1826 |
| net_win_rate | 0.3240 |
| gross_profit_factor | 0.5891 |
| gross_win_rate | 0.3776 |
| sharpe_ratio | -12.1037 |
| sortino_ratio | -4.9268 |
| max_drawdown | 0.9755 |
| cagr | -0.9322 |
| net_avg_win | 15.6652 |
| net_avg_loss | -41.1277 |
| avg_hold_time_bars | 7.8858 |
| exposure | 0.2819 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
