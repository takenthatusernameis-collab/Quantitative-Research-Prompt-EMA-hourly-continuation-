# EMA Hourly Continuation — GHX/USDT P8_200

**Symbol:** GHX/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 298 |
| net_profit_factor | 0.3212 |
| net_win_rate | 0.3624 |
| gross_profit_factor | 0.4855 |
| gross_win_rate | 0.3691 |
| sharpe_ratio | -6.6837 |
| sortino_ratio | -2.2010 |
| max_drawdown | 0.7893 |
| cagr | -0.6543 |
| net_avg_win | 33.5831 |
| net_avg_loss | -59.4373 |
| avg_hold_time_bars | 28.6510 |
| exposure | 0.7115 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
