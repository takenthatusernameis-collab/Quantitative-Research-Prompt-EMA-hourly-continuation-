# EMA Hourly Continuation — AGI/USDT P144_200

**Symbol:** AGI/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 193 |
| net_profit_factor | 0.4680 |
| net_win_rate | 0.4508 |
| gross_profit_factor | 0.8662 |
| gross_win_rate | 0.4663 |
| sharpe_ratio | -3.8795 |
| sortino_ratio | -1.0178 |
| max_drawdown | 0.5167 |
| cagr | -0.3926 |
| net_avg_win | 50.0315 |
| net_avg_loss | -87.7474 |
| avg_hold_time_bars | 7.8756 |
| exposure | 0.1267 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
