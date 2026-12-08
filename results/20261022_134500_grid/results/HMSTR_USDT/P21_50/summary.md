# EMA Hourly Continuation — HMSTR/USDT P21_50

**Symbol:** HMSTR/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 600 |
| net_profit_factor | 0.3938 |
| net_win_rate | 0.4267 |
| gross_profit_factor | 0.7610 |
| gross_win_rate | 0.4433 |
| sharpe_ratio | -9.1909 |
| sortino_ratio | -4.3009 |
| max_drawdown | 0.9529 |
| cagr | -0.8839 |
| net_avg_win | 24.0438 |
| net_avg_loss | -45.4402 |
| avg_hold_time_bars | 4.2550 |
| exposure | 0.2127 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
