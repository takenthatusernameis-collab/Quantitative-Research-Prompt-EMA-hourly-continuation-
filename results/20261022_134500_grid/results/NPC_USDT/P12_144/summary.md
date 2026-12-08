# EMA Hourly Continuation — NPC/USDT P12_144

**Symbol:** NPC/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 328 |
| net_profit_factor | 0.6492 |
| net_win_rate | 0.4634 |
| gross_profit_factor | 0.8482 |
| gross_win_rate | 0.4634 |
| sharpe_ratio | -3.2212 |
| sortino_ratio | -1.1064 |
| max_drawdown | 0.5265 |
| cagr | -0.4134 |
| net_avg_win | 63.1066 |
| net_avg_loss | -83.9564 |
| avg_hold_time_bars | 21.0488 |
| exposure | 0.5753 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
