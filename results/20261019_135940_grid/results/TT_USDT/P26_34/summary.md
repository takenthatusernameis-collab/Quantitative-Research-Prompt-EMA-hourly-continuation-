# EMA Hourly Continuation — TT/USDT P26_34

**Symbol:** TT/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1294 |
| net_profit_factor | 0.1487 |
| net_win_rate | 0.2287 |
| gross_profit_factor | 0.5700 |
| gross_win_rate | 0.2759 |
| sharpe_ratio | -18.6025 |
| sortino_ratio | -9.8118 |
| max_drawdown | 1.0000 |
| cagr | -0.9936 |
| net_avg_win | 5.8991 |
| net_avg_loss | -11.7696 |
| avg_hold_time_bars | 3.4590 |
| exposure | 0.2025 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
