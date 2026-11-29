# EMA Hourly Continuation — TT/USDT P12_50

**Symbol:** TT/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1195 |
| net_profit_factor | 0.3644 |
| net_win_rate | 0.3138 |
| gross_profit_factor | 0.6637 |
| gross_win_rate | 0.3238 |
| sharpe_ratio | -12.9895 |
| sortino_ratio | -6.3574 |
| max_drawdown | 0.9996 |
| cagr | -0.9558 |
| net_avg_win | 15.2793 |
| net_avg_loss | -19.1780 |
| avg_hold_time_bars | 7.7021 |
| exposure | 0.4165 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
