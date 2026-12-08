# EMA Hourly Continuation — GHX/USDT P26_34

**Symbol:** GHX/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 573 |
| net_profit_factor | 0.1697 |
| net_win_rate | 0.3019 |
| gross_profit_factor | 0.5267 |
| gross_win_rate | 0.3613 |
| sharpe_ratio | -15.3361 |
| sortino_ratio | -7.3053 |
| max_drawdown | 0.9958 |
| cagr | -0.9816 |
| net_avg_win | 11.7683 |
| net_avg_loss | -29.9845 |
| avg_hold_time_bars | 3.2216 |
| exposure | 0.1538 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
