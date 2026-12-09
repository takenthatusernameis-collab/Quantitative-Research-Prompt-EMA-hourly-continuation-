# EMA Hourly Continuation — DAO/USDT P21_200

**Symbol:** DAO/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 356 |
| net_profit_factor | 0.2500 |
| net_win_rate | 0.3174 |
| gross_profit_factor | 0.3868 |
| gross_win_rate | 0.3202 |
| sharpe_ratio | -8.7469 |
| sortino_ratio | -3.1604 |
| max_drawdown | 0.8802 |
| cagr | -0.7845 |
| net_avg_win | 25.8969 |
| net_avg_loss | -48.1668 |
| avg_hold_time_bars | 20.1039 |
| exposure | 0.5964 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
