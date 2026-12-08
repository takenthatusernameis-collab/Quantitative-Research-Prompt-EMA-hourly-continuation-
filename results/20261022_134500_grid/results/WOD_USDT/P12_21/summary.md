# EMA Hourly Continuation — WOD/USDT P12_21

**Symbol:** WOD/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 699 |
| net_profit_factor | 0.1408 |
| net_win_rate | 0.3720 |
| gross_profit_factor | 0.6721 |
| gross_win_rate | 0.4020 |
| sharpe_ratio | -13.9529 |
| sortino_ratio | -7.0334 |
| max_drawdown | 0.9958 |
| cagr | -0.9814 |
| net_avg_win | 6.2735 |
| net_avg_loss | -26.3978 |
| avg_hold_time_bars | 2.7897 |
| exposure | 0.1625 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
