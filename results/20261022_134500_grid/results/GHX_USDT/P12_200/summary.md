# EMA Hourly Continuation — GHX/USDT P12_200

**Symbol:** GHX/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 303 |
| net_profit_factor | 0.3313 |
| net_win_rate | 0.3663 |
| gross_profit_factor | 0.5201 |
| gross_win_rate | 0.3696 |
| sharpe_ratio | -6.7806 |
| sortino_ratio | -2.2563 |
| max_drawdown | 0.7871 |
| cagr | -0.6635 |
| net_avg_win | 34.5902 |
| net_avg_loss | -60.3664 |
| avg_hold_time_bars | 25.6766 |
| exposure | 0.6483 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
