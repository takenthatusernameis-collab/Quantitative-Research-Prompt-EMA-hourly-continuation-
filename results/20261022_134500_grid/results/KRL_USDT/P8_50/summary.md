# EMA Hourly Continuation — KRL/USDT P8_50

**Symbol:** KRL/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 290 |
| net_profit_factor | 0.2996 |
| net_win_rate | 0.3862 |
| gross_profit_factor | 0.9852 |
| gross_win_rate | 0.4862 |
| sharpe_ratio | -8.6687 |
| sortino_ratio | -2.8853 |
| max_drawdown | 0.8818 |
| cagr | -0.7881 |
| net_avg_win | 33.6401 |
| net_avg_loss | -70.6399 |
| avg_hold_time_bars | 22.2690 |
| exposure | 0.5382 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
