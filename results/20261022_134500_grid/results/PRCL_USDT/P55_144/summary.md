# EMA Hourly Continuation — PRCL/USDT P55_144

**Symbol:** PRCL/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 385 |
| net_profit_factor | 0.5387 |
| net_win_rate | 0.4104 |
| gross_profit_factor | 0.7739 |
| gross_win_rate | 0.4156 |
| sharpe_ratio | -6.2875 |
| sortino_ratio | -2.3326 |
| max_drawdown | 0.8105 |
| cagr | -0.6786 |
| net_avg_win | 58.4942 |
| net_avg_loss | -75.5816 |
| avg_hold_time_bars | 7.8597 |
| exposure | 0.2501 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
