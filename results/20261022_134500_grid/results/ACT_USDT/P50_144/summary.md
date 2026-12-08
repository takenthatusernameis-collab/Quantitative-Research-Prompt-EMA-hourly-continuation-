# EMA Hourly Continuation — ACT/USDT P50_144

**Symbol:** ACT/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 227 |
| net_profit_factor | 0.6164 |
| net_win_rate | 0.4626 |
| gross_profit_factor | 0.8679 |
| gross_win_rate | 0.4626 |
| sharpe_ratio | -3.1311 |
| sortino_ratio | -0.8958 |
| max_drawdown | 0.4892 |
| cagr | -0.3480 |
| net_avg_win | 67.8343 |
| net_avg_loss | -94.7212 |
| avg_hold_time_bars | 19.5639 |
| exposure | 0.3701 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
