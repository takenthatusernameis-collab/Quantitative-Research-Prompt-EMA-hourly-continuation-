# EMA Hourly Continuation — SPA/USDT P26_89

**Symbol:** SPA/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 422 |
| net_profit_factor | 0.3939 |
| net_win_rate | 0.4005 |
| gross_profit_factor | 0.7068 |
| gross_win_rate | 0.4100 |
| sharpe_ratio | -7.5797 |
| sortino_ratio | -2.9987 |
| max_drawdown | 0.8603 |
| cagr | -0.7606 |
| net_avg_win | 33.0339 |
| net_avg_loss | -56.0147 |
| avg_hold_time_bars | 9.1754 |
| exposure | 0.3227 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
