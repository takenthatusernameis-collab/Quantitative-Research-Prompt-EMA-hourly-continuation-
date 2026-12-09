# EMA Hourly Continuation — DAO/USDT P8_21

**Symbol:** DAO/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1155 |
| net_profit_factor | 0.1770 |
| net_win_rate | 0.2779 |
| gross_profit_factor | 0.4056 |
| gross_win_rate | 0.3048 |
| sharpe_ratio | -21.5313 |
| sortino_ratio | -14.3090 |
| max_drawdown | 1.0000 |
| cagr | -0.9993 |
| net_avg_win | 6.7012 |
| net_avg_loss | -14.5691 |
| avg_hold_time_bars | 3.1593 |
| exposure | 0.3041 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
