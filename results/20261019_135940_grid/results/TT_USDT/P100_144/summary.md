# EMA Hourly Continuation — TT/USDT P100_144

**Symbol:** TT/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 764 |
| net_profit_factor | 0.2291 |
| net_win_rate | 0.2565 |
| gross_profit_factor | 0.5125 |
| gross_win_rate | 0.2762 |
| sharpe_ratio | -12.6039 |
| sortino_ratio | -5.0071 |
| max_drawdown | 0.9983 |
| cagr | -0.9196 |
| net_avg_win | 15.1355 |
| net_avg_loss | -22.7980 |
| avg_hold_time_bars | 5.2736 |
| exposure | 0.1823 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
