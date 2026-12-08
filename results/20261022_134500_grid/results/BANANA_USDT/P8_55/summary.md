# EMA Hourly Continuation — BANANA/USDT P8_55

**Symbol:** BANANA/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 507 |
| net_profit_factor | 0.5736 |
| net_win_rate | 0.4675 |
| gross_profit_factor | 0.9558 |
| gross_win_rate | 0.4852 |
| sharpe_ratio | -5.4715 |
| sortino_ratio | -2.3370 |
| max_drawdown | 0.7883 |
| cagr | -0.6752 |
| net_avg_win | 44.7482 |
| net_avg_loss | -68.4765 |
| avg_hold_time_bars | 12.8205 |
| exposure | 0.5373 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
