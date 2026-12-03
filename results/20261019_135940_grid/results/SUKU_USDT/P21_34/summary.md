# EMA Hourly Continuation — SUKU/USDT P21_34

**Symbol:** SUKU/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 927 |
| net_profit_factor | 0.3494 |
| net_win_rate | 0.3894 |
| gross_profit_factor | 0.8870 |
| gross_win_rate | 0.4380 |
| sharpe_ratio | -9.7988 |
| sortino_ratio | -4.2436 |
| max_drawdown | 0.9952 |
| cagr | -0.8799 |
| net_avg_win | 14.8072 |
| net_avg_loss | -27.0258 |
| avg_hold_time_bars | 4.2869 |
| exposure | 0.1806 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
