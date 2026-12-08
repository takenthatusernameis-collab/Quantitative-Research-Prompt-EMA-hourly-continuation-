# EMA Hourly Continuation — ADX/USDT P50_55

**Symbol:** ADX/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 362 |
| net_profit_factor | 0.1498 |
| net_win_rate | 0.3149 |
| gross_profit_factor | 0.8229 |
| gross_win_rate | 0.4227 |
| sharpe_ratio | -12.9999 |
| sortino_ratio | -5.2327 |
| max_drawdown | 0.9803 |
| cagr | -0.9426 |
| net_avg_win | 15.1511 |
| net_avg_loss | -46.4823 |
| avg_hold_time_bars | 2.2099 |
| exposure | 0.0667 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
