# EMA Hourly Continuation — ZEUS/USDT P8_50

**Symbol:** ZEUS/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 837 |
| net_profit_factor | 0.5427 |
| net_win_rate | 0.3668 |
| gross_profit_factor | 0.7877 |
| gross_win_rate | 0.3716 |
| sharpe_ratio | -11.1969 |
| sortino_ratio | -6.1362 |
| max_drawdown | 0.9835 |
| cagr | -0.9494 |
| net_avg_win | 38.0129 |
| net_avg_loss | -40.5703 |
| avg_hold_time_bars | 6.8292 |
| exposure | 0.4763 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
