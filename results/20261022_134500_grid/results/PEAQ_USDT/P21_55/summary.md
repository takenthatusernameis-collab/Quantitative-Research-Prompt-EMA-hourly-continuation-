# EMA Hourly Continuation — PEAQ/USDT P21_55

**Symbol:** PEAQ/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 500 |
| net_profit_factor | 0.5212 |
| net_win_rate | 0.4560 |
| gross_profit_factor | 0.8060 |
| gross_win_rate | 0.4600 |
| sharpe_ratio | -5.7004 |
| sortino_ratio | -2.4280 |
| max_drawdown | 0.8188 |
| cagr | -0.6888 |
| net_avg_win | 38.0957 |
| net_avg_loss | -61.2659 |
| avg_hold_time_bars | 5.5180 |
| exposure | 0.2299 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
