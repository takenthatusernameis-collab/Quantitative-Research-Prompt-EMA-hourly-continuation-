# EMA Hourly Continuation — COW/USDT P12_50

**Symbol:** COW/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 503 |
| net_profit_factor | 0.4968 |
| net_win_rate | 0.4553 |
| gross_profit_factor | 0.8270 |
| gross_win_rate | 0.4632 |
| sharpe_ratio | -6.0553 |
| sortino_ratio | -2.5734 |
| max_drawdown | 0.8238 |
| cagr | -0.7117 |
| net_avg_win | 35.3684 |
| net_avg_loss | -59.5046 |
| avg_hold_time_bars | 9.3260 |
| exposure | 0.3878 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
