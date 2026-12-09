# EMA Hourly Continuation — SCR/USDT P12_26

**Symbol:** SCR/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 717 |
| net_profit_factor | 0.3802 |
| net_win_rate | 0.4254 |
| gross_profit_factor | 0.8007 |
| gross_win_rate | 0.4519 |
| sharpe_ratio | -10.2859 |
| sortino_ratio | -5.2524 |
| max_drawdown | 0.9736 |
| cagr | -0.9285 |
| net_avg_win | 19.5664 |
| net_avg_loss | -38.1023 |
| avg_hold_time_bars | 3.1841 |
| exposure | 0.1903 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
