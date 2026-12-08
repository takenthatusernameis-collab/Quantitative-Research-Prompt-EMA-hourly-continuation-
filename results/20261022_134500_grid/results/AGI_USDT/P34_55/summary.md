# EMA Hourly Continuation — AGI/USDT P34_55

**Symbol:** AGI/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 392 |
| net_profit_factor | 0.3886 |
| net_win_rate | 0.4184 |
| gross_profit_factor | 0.8795 |
| gross_win_rate | 0.4515 |
| sharpe_ratio | -7.4134 |
| sortino_ratio | -2.8073 |
| max_drawdown | 0.8514 |
| cagr | -0.7514 |
| net_avg_win | 33.0031 |
| net_avg_loss | -61.0812 |
| avg_hold_time_bars | 4.7066 |
| exposure | 0.1537 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
