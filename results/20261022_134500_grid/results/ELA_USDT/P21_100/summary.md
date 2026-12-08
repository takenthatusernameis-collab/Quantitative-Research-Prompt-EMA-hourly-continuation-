# EMA Hourly Continuation — ELA/USDT P21_100

**Symbol:** ELA/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 457 |
| net_profit_factor | 0.3971 |
| net_win_rate | 0.4026 |
| gross_profit_factor | 0.6403 |
| gross_win_rate | 0.4070 |
| sharpe_ratio | -7.1426 |
| sortino_ratio | -2.8959 |
| max_drawdown | 0.8567 |
| cagr | -0.7547 |
| net_avg_win | 30.5715 |
| net_avg_loss | -51.8916 |
| avg_hold_time_bars | 10.1379 |
| exposure | 0.3861 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
