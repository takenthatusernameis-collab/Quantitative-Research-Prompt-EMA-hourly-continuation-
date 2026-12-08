# EMA Hourly Continuation — ACT/USDT P89_144

**Symbol:** ACT/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 233 |
| net_profit_factor | 0.4911 |
| net_win_rate | 0.4335 |
| gross_profit_factor | 0.7415 |
| gross_win_rate | 0.4335 |
| sharpe_ratio | -4.3745 |
| sortino_ratio | -1.2791 |
| max_drawdown | 0.5751 |
| cagr | -0.4546 |
| net_avg_win | 53.8963 |
| net_avg_loss | -83.9740 |
| avg_hold_time_bars | 9.2361 |
| exposure | 0.1793 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
