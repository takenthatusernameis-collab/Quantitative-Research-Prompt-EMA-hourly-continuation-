# EMA Hourly Continuation — GAS/USDT P20_100

**Symbol:** GAS/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 337 |
| net_profit_factor | 0.5245 |
| net_win_rate | 0.4718 |
| gross_profit_factor | 0.9024 |
| gross_win_rate | 0.4748 |
| sharpe_ratio | -4.8211 |
| sortino_ratio | -1.6818 |
| max_drawdown | 0.6857 |
| cagr | -0.5577 |
| net_avg_win | 46.6859 |
| net_avg_loss | -79.5070 |
| avg_hold_time_bars | 16.9614 |
| exposure | 0.4763 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
