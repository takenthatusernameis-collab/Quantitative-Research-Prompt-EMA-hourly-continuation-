# EMA Hourly Continuation — GAS/USDT P34_200

**Symbol:** GAS/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 245 |
| net_profit_factor | 0.4892 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.8379 |
| gross_win_rate | 0.4449 |
| sharpe_ratio | -4.9242 |
| sortino_ratio | -1.4737 |
| max_drawdown | 0.6319 |
| cagr | -0.5083 |
| net_avg_win | 56.7180 |
| net_avg_loss | -86.9499 |
| avg_hold_time_bars | 23.4939 |
| exposure | 0.4797 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
