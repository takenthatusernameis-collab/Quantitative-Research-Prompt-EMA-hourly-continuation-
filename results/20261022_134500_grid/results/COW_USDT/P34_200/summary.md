# EMA Hourly Continuation — COW/USDT P34_200

**Symbol:** COW/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 191 |
| net_profit_factor | 0.8741 |
| net_win_rate | 0.5393 |
| gross_profit_factor | 1.2018 |
| gross_win_rate | 0.5445 |
| sharpe_ratio | -0.7381 |
| sortino_ratio | -0.1944 |
| max_drawdown | 0.2528 |
| cagr | -0.0910 |
| net_avg_win | 83.1804 |
| net_avg_loss | -111.3854 |
| avg_hold_time_bars | 33.5550 |
| exposure | 0.5298 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
