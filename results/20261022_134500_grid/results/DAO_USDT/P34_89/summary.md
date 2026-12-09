# EMA Hourly Continuation — DAO/USDT P34_89

**Symbol:** DAO/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 571 |
| net_profit_factor | 0.1984 |
| net_win_rate | 0.2644 |
| gross_profit_factor | 0.3765 |
| gross_win_rate | 0.2785 |
| sharpe_ratio | -14.5754 |
| sortino_ratio | -6.7948 |
| max_drawdown | 0.9914 |
| cagr | -0.9680 |
| net_avg_win | 16.2460 |
| net_avg_loss | -29.4373 |
| avg_hold_time_bars | 5.9440 |
| exposure | 0.2828 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
