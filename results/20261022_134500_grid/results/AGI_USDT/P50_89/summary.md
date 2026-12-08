# EMA Hourly Continuation — AGI/USDT P50_89

**Symbol:** AGI/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 314 |
| net_profit_factor | 0.5715 |
| net_win_rate | 0.4809 |
| gross_profit_factor | 0.9850 |
| gross_win_rate | 0.4873 |
| sharpe_ratio | -4.1638 |
| sortino_ratio | -1.4209 |
| max_drawdown | 0.6075 |
| cagr | -0.4860 |
| net_avg_win | 52.8332 |
| net_avg_loss | -85.6412 |
| avg_hold_time_bars | 6.4809 |
| exposure | 0.1696 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
