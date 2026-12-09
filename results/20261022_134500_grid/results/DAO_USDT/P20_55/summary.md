# EMA Hourly Continuation — DAO/USDT P20_55

**Symbol:** DAO/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 735 |
| net_profit_factor | 0.2269 |
| net_win_rate | 0.2803 |
| gross_profit_factor | 0.4465 |
| gross_win_rate | 0.2993 |
| sharpe_ratio | -16.0102 |
| sortino_ratio | -8.4323 |
| max_drawdown | 0.9972 |
| cagr | -0.9860 |
| net_avg_win | 14.2033 |
| net_avg_loss | -24.3801 |
| avg_hold_time_bars | 4.9741 |
| exposure | 0.3047 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
