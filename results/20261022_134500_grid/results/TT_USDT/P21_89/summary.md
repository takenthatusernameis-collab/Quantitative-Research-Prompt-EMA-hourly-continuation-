# EMA Hourly Continuation — TT/USDT P21_89

**Symbol:** TT/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1048 |
| net_profit_factor | 0.3863 |
| net_win_rate | 0.3073 |
| gross_profit_factor | 0.6521 |
| gross_win_rate | 0.3149 |
| sharpe_ratio | -12.1178 |
| sortino_ratio | -5.5435 |
| max_drawdown | 0.9990 |
| cagr | -0.9331 |
| net_avg_win | 19.5247 |
| net_avg_loss | -22.4188 |
| avg_hold_time_bars | 8.5639 |
| exposure | 0.4061 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
