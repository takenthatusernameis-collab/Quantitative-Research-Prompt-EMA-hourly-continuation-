# EMA Hourly Continuation — SCR/USDT P26_144

**Symbol:** SCR/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 293 |
| net_profit_factor | 0.6461 |
| net_win_rate | 0.4846 |
| gross_profit_factor | 0.9500 |
| gross_win_rate | 0.4846 |
| sharpe_ratio | -3.2610 |
| sortino_ratio | -1.0519 |
| max_drawdown | 0.5231 |
| cagr | -0.4047 |
| net_avg_win | 65.3842 |
| net_avg_loss | -95.1713 |
| avg_hold_time_bars | 19.0512 |
| exposure | 0.4652 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
