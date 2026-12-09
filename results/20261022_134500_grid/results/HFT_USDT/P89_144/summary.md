# EMA Hourly Continuation — HFT/USDT P89_144

**Symbol:** HFT/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 291 |
| net_profit_factor | 0.5763 |
| net_win_rate | 0.4674 |
| gross_profit_factor | 0.9529 |
| gross_win_rate | 0.4811 |
| sharpe_ratio | -4.0014 |
| sortino_ratio | -1.3040 |
| max_drawdown | 0.5754 |
| cagr | -0.4611 |
| net_avg_win | 57.4377 |
| net_avg_loss | -87.4441 |
| avg_hold_time_bars | 5.7320 |
| exposure | 0.1379 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
