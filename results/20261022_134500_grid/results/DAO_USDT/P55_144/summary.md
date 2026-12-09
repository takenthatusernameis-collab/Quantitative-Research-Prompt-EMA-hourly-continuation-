# EMA Hourly Continuation — DAO/USDT P55_144

**Symbol:** DAO/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 400 |
| net_profit_factor | 0.1910 |
| net_win_rate | 0.3025 |
| gross_profit_factor | 0.3706 |
| gross_win_rate | 0.3125 |
| sharpe_ratio | -10.5124 |
| sortino_ratio | -4.0803 |
| max_drawdown | 0.9339 |
| cagr | -0.8614 |
| net_avg_win | 18.2060 |
| net_avg_loss | -41.3458 |
| avg_hold_time_bars | 8.5725 |
| exposure | 0.2858 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
