# EMA Hourly Continuation — GAS/USDT P34_55

**Symbol:** GAS/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 490 |
| net_profit_factor | 0.2828 |
| net_win_rate | 0.3571 |
| gross_profit_factor | 0.7605 |
| gross_win_rate | 0.4143 |
| sharpe_ratio | -11.6104 |
| sortino_ratio | -5.0326 |
| max_drawdown | 0.9707 |
| cagr | -0.9225 |
| net_avg_win | 21.8513 |
| net_avg_loss | -42.9304 |
| avg_hold_time_bars | 4.2531 |
| exposure | 0.1737 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
