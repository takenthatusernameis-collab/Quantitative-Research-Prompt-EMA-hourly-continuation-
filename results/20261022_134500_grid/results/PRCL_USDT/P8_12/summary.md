# EMA Hourly Continuation — PRCL/USDT P8_12

**Symbol:** PRCL/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1034 |
| net_profit_factor | 0.2715 |
| net_win_rate | 0.3182 |
| gross_profit_factor | 0.6682 |
| gross_win_rate | 0.3714 |
| sharpe_ratio | -18.9278 |
| sortino_ratio | -11.7999 |
| max_drawdown | 0.9998 |
| cagr | -0.9979 |
| net_avg_win | 11.3267 |
| net_avg_loss | -19.4674 |
| avg_hold_time_bars | 2.0532 |
| exposure | 0.1755 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
