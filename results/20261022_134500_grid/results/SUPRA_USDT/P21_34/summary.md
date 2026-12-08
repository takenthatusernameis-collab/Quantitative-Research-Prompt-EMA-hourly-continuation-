# EMA Hourly Continuation — SUPRA/USDT P21_34

**Symbol:** SUPRA/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 715 |
| net_profit_factor | 0.4327 |
| net_win_rate | 0.3720 |
| gross_profit_factor | 0.7661 |
| gross_win_rate | 0.3818 |
| sharpe_ratio | -11.9477 |
| sortino_ratio | -6.1270 |
| max_drawdown | 0.9854 |
| cagr | -0.9533 |
| net_avg_win | 28.2415 |
| net_avg_loss | -38.6682 |
| avg_hold_time_bars | 2.3119 |
| exposure | 0.1378 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
