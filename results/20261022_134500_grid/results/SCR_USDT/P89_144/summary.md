# EMA Hourly Continuation — SCR/USDT P89_144

**Symbol:** SCR/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 291 |
| net_profit_factor | 0.6773 |
| net_win_rate | 0.5395 |
| gross_profit_factor | 1.1871 |
| gross_win_rate | 0.5464 |
| sharpe_ratio | -2.6870 |
| sortino_ratio | -0.8786 |
| max_drawdown | 0.4827 |
| cagr | -0.3451 |
| net_avg_win | 58.8136 |
| net_avg_loss | -101.7384 |
| avg_hold_time_bars | 5.4364 |
| exposure | 0.1318 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
