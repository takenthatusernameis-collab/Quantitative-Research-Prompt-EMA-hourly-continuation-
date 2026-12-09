# EMA Hourly Continuation — SCR/USDT P12_144

**Symbol:** SCR/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 297 |
| net_profit_factor | 0.7095 |
| net_win_rate | 0.4916 |
| gross_profit_factor | 0.9653 |
| gross_win_rate | 0.4949 |
| sharpe_ratio | -2.4258 |
| sortino_ratio | -0.8007 |
| max_drawdown | 0.4302 |
| cagr | -0.3151 |
| net_avg_win | 67.6914 |
| net_avg_loss | -92.2423 |
| avg_hold_time_bars | 26.0943 |
| exposure | 0.6458 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
