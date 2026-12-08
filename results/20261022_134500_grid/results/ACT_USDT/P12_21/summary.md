# EMA Hourly Continuation — ACT/USDT P12_21

**Symbol:** ACT/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 591 |
| net_profit_factor | 0.4075 |
| net_win_rate | 0.4078 |
| gross_profit_factor | 0.7769 |
| gross_win_rate | 0.4247 |
| sharpe_ratio | -8.9218 |
| sortino_ratio | -4.1519 |
| max_drawdown | 0.9376 |
| cagr | -0.8647 |
| net_avg_win | 26.6898 |
| net_avg_loss | -45.1043 |
| avg_hold_time_bars | 4.5888 |
| exposure | 0.2260 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
