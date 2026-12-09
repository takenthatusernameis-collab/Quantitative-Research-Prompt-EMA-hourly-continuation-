# EMA Hourly Continuation — DAO/USDT P55_200

**Symbol:** DAO/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 323 |
| net_profit_factor | 0.1952 |
| net_win_rate | 0.3003 |
| gross_profit_factor | 0.3266 |
| gross_win_rate | 0.3065 |
| sharpe_ratio | -9.0338 |
| sortino_ratio | -3.1190 |
| max_drawdown | 0.8757 |
| cagr | -0.7810 |
| net_avg_win | 21.8810 |
| net_avg_loss | -48.1123 |
| avg_hold_time_bars | 14.0898 |
| exposure | 0.3792 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
