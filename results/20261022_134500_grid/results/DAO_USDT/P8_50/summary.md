# EMA Hourly Continuation — DAO/USDT P8_50

**Symbol:** DAO/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 859 |
| net_profit_factor | 0.2181 |
| net_win_rate | 0.2957 |
| gross_profit_factor | 0.4095 |
| gross_win_rate | 0.3143 |
| sharpe_ratio | -16.0536 |
| sortino_ratio | -9.0786 |
| max_drawdown | 0.9980 |
| cagr | -0.9890 |
| net_avg_win | 10.9617 |
| net_avg_loss | -21.0966 |
| avg_hold_time_bars | 6.7183 |
| exposure | 0.4809 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
