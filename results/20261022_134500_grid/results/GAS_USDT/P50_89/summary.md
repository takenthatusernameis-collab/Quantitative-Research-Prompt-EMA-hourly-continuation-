# EMA Hourly Continuation — GAS/USDT P50_89

**Symbol:** GAS/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 371 |
| net_profit_factor | 0.3900 |
| net_win_rate | 0.4259 |
| gross_profit_factor | 0.8289 |
| gross_win_rate | 0.4447 |
| sharpe_ratio | -7.6935 |
| sortino_ratio | -2.8662 |
| max_drawdown | 0.8563 |
| cagr | -0.7550 |
| net_avg_win | 34.5639 |
| net_avg_loss | -65.7490 |
| avg_hold_time_bars | 6.8410 |
| exposure | 0.2115 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
