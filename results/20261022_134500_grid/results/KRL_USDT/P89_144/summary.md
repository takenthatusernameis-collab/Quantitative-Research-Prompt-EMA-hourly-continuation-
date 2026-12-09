# EMA Hourly Continuation — KRL/USDT P89_144

**Symbol:** KRL/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 139 |
| net_profit_factor | 0.1633 |
| net_win_rate | 0.3237 |
| gross_profit_factor | 0.8117 |
| gross_win_rate | 0.4388 |
| sharpe_ratio | -7.8746 |
| sortino_ratio | -1.9435 |
| max_drawdown | 0.7848 |
| cagr | -0.6724 |
| net_avg_win | 33.9718 |
| net_avg_loss | -99.5760 |
| avg_hold_time_bars | 12.7698 |
| exposure | 0.1479 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
