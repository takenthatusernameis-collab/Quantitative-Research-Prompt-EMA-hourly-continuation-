# EMA Hourly Continuation — DAO/USDT P20_200

**Symbol:** DAO/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 361 |
| net_profit_factor | 0.2423 |
| net_win_rate | 0.3102 |
| gross_profit_factor | 0.3819 |
| gross_win_rate | 0.3158 |
| sharpe_ratio | -9.0077 |
| sortino_ratio | -3.2726 |
| max_drawdown | 0.8894 |
| cagr | -0.7973 |
| net_avg_win | 25.3425 |
| net_avg_loss | -47.0484 |
| avg_hold_time_bars | 19.8033 |
| exposure | 0.5958 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
