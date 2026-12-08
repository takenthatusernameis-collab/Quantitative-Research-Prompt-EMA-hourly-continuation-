# EMA Hourly Continuation — COW/USDT P50_89

**Symbol:** COW/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 353 |
| net_profit_factor | 0.4577 |
| net_win_rate | 0.4193 |
| gross_profit_factor | 0.8422 |
| gross_win_rate | 0.4448 |
| sharpe_ratio | -6.3746 |
| sortino_ratio | -2.2941 |
| max_drawdown | 0.7803 |
| cagr | -0.6663 |
| net_avg_win | 44.4981 |
| net_avg_loss | -70.1870 |
| avg_hold_time_bars | 5.1841 |
| exposure | 0.1513 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
