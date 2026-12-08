# EMA Hourly Continuation — PORTAL/USDT P12_21

**Symbol:** PORTAL/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 858 |
| net_profit_factor | 0.2828 |
| net_win_rate | 0.3904 |
| gross_profit_factor | 0.5864 |
| gross_win_rate | 0.4161 |
| sharpe_ratio | -13.2208 |
| sortino_ratio | -7.4268 |
| max_drawdown | 0.9942 |
| cagr | -0.9763 |
| net_avg_win | 11.7009 |
| net_avg_loss | -26.5019 |
| avg_hold_time_bars | 2.4441 |
| exposure | 0.1747 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
