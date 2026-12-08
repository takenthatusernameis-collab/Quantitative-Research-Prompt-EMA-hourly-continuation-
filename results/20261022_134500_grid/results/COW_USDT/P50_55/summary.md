# EMA Hourly Continuation — COW/USDT P50_55

**Symbol:** COW/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 422 |
| net_profit_factor | 0.1912 |
| net_win_rate | 0.3507 |
| gross_profit_factor | 0.7497 |
| gross_win_rate | 0.4171 |
| sharpe_ratio | -11.5815 |
| sortino_ratio | -4.6693 |
| max_drawdown | 0.9686 |
| cagr | -0.9185 |
| net_avg_win | 15.4763 |
| net_avg_loss | -43.7108 |
| avg_hold_time_bars | 2.7796 |
| exposure | 0.0970 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
