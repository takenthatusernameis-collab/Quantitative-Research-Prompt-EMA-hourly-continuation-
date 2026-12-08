# EMA Hourly Continuation — ALICE/USDT P21_34

**Symbol:** ALICE/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 621 |
| net_profit_factor | 0.3641 |
| net_win_rate | 0.3881 |
| gross_profit_factor | 0.8865 |
| gross_win_rate | 0.4412 |
| sharpe_ratio | -11.3479 |
| sortino_ratio | -5.4798 |
| max_drawdown | 0.9769 |
| cagr | -0.9358 |
| net_avg_win | 23.2058 |
| net_avg_loss | -40.4204 |
| avg_hold_time_bars | 2.9404 |
| exposure | 0.1522 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
