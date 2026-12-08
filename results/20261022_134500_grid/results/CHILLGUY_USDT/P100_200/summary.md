# EMA Hourly Continuation — CHILLGUY/USDT P100_200

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 221 |
| net_profit_factor | 0.7827 |
| net_win_rate | 0.5068 |
| gross_profit_factor | 1.0178 |
| gross_win_rate | 0.5068 |
| sharpe_ratio | -1.5063 |
| sortino_ratio | -0.4340 |
| max_drawdown | 0.2773 |
| cagr | -0.1825 |
| net_avg_win | 77.5475 |
| net_avg_loss | -101.8078 |
| avg_hold_time_bars | 10.5566 |
| exposure | 0.1944 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
