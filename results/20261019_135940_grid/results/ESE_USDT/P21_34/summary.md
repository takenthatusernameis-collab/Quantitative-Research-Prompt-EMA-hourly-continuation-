# EMA Hourly Continuation — ESE/USDT P21_34

**Symbol:** ESE/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 974 |
| net_profit_factor | 0.3159 |
| net_win_rate | 0.3953 |
| gross_profit_factor | 0.7169 |
| gross_win_rate | 0.4230 |
| sharpe_ratio | -10.4844 |
| sortino_ratio | -4.5797 |
| max_drawdown | 0.9980 |
| cagr | -0.9151 |
| net_avg_win | 11.9695 |
| net_avg_loss | -24.7671 |
| avg_hold_time_bars | 4.7423 |
| exposure | 0.2100 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
