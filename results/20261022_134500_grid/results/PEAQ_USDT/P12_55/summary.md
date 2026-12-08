# EMA Hourly Continuation — PEAQ/USDT P12_55

**Symbol:** PEAQ/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 576 |
| net_profit_factor | 0.5653 |
| net_win_rate | 0.4688 |
| gross_profit_factor | 0.8607 |
| gross_win_rate | 0.4740 |
| sharpe_ratio | -5.3564 |
| sortino_ratio | -2.4367 |
| max_drawdown | 0.8249 |
| cagr | -0.6917 |
| net_avg_win | 38.5485 |
| net_avg_loss | -60.1725 |
| avg_hold_time_bars | 7.8628 |
| exposure | 0.3774 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
