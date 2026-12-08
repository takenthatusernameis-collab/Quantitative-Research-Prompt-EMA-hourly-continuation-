# EMA Hourly Continuation — ALICE/USDT P8_144

**Symbol:** ALICE/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 409 |
| net_profit_factor | 0.6186 |
| net_win_rate | 0.4719 |
| gross_profit_factor | 0.8736 |
| gross_win_rate | 0.4792 |
| sharpe_ratio | -3.8543 |
| sortino_ratio | -1.4913 |
| max_drawdown | 0.6452 |
| cagr | -0.5043 |
| net_avg_win | 51.9073 |
| net_avg_loss | -74.9742 |
| avg_hold_time_bars | 18.9511 |
| exposure | 0.6459 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
