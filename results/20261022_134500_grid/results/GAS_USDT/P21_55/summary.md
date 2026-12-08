# EMA Hourly Continuation — GAS/USDT P21_55

**Symbol:** GAS/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 480 |
| net_profit_factor | 0.3906 |
| net_win_rate | 0.4021 |
| gross_profit_factor | 0.8093 |
| gross_win_rate | 0.4354 |
| sharpe_ratio | -8.7134 |
| sortino_ratio | -3.6959 |
| max_drawdown | 0.9173 |
| cagr | -0.8321 |
| net_avg_win | 30.3248 |
| net_avg_loss | -52.2117 |
| avg_hold_time_bars | 6.8833 |
| exposure | 0.2753 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
