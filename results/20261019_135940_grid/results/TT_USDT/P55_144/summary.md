# EMA Hourly Continuation — TT/USDT P55_144

**Symbol:** TT/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 811 |
| net_profit_factor | 0.3341 |
| net_win_rate | 0.2959 |
| gross_profit_factor | 0.5704 |
| gross_win_rate | 0.3046 |
| sharpe_ratio | -10.8754 |
| sortino_ratio | -4.3734 |
| max_drawdown | 0.9955 |
| cagr | -0.8819 |
| net_avg_win | 20.8143 |
| net_avg_loss | -26.1817 |
| avg_hold_time_bars | 8.4723 |
| exposure | 0.3109 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
