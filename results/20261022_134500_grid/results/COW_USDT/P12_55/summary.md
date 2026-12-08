# EMA Hourly Continuation — COW/USDT P12_55

**Symbol:** COW/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 472 |
| net_profit_factor | 0.5276 |
| net_win_rate | 0.4640 |
| gross_profit_factor | 0.8768 |
| gross_win_rate | 0.4788 |
| sharpe_ratio | -5.3619 |
| sortino_ratio | -2.2013 |
| max_drawdown | 0.7768 |
| cagr | -0.6579 |
| net_avg_win | 39.3942 |
| net_avg_loss | -64.6377 |
| avg_hold_time_bars | 10.5720 |
| exposure | 0.4125 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
