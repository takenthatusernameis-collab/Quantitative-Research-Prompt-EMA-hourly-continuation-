# EMA Hourly Continuation — MORPHO/USDT P12_100

**Symbol:** MORPHO/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 355 |
| net_profit_factor | 0.5704 |
| net_win_rate | 0.4479 |
| gross_profit_factor | 0.8549 |
| gross_win_rate | 0.4592 |
| sharpe_ratio | -4.4150 |
| sortino_ratio | -1.5956 |
| max_drawdown | 0.6515 |
| cagr | -0.5245 |
| net_avg_win | 53.3331 |
| net_avg_loss | -75.8546 |
| avg_hold_time_bars | 19.4507 |
| exposure | 0.5754 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
