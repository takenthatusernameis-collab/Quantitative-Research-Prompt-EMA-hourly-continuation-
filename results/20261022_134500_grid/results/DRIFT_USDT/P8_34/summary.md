# EMA Hourly Continuation — DRIFT/USDT P8_34

**Symbol:** DRIFT/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 669 |
| net_profit_factor | 0.5964 |
| net_win_rate | 0.4723 |
| gross_profit_factor | 0.9687 |
| gross_win_rate | 0.4828 |
| sharpe_ratio | -6.0469 |
| sortino_ratio | -2.9939 |
| max_drawdown | 0.8729 |
| cagr | -0.7609 |
| net_avg_win | 40.1709 |
| net_avg_loss | -60.2978 |
| avg_hold_time_bars | 6.8251 |
| exposure | 0.3805 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
