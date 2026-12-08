# EMA Hourly Continuation — XRD/USDT P50_144

**Symbol:** XRD/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 230 |
| net_profit_factor | 0.4801 |
| net_win_rate | 0.4261 |
| gross_profit_factor | 0.7629 |
| gross_win_rate | 0.4391 |
| sharpe_ratio | -4.1814 |
| sortino_ratio | -1.1932 |
| max_drawdown | 0.5792 |
| cagr | -0.4442 |
| net_avg_win | 52.0746 |
| net_avg_loss | -80.5301 |
| avg_hold_time_bars | 16.3565 |
| exposure | 0.3135 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
