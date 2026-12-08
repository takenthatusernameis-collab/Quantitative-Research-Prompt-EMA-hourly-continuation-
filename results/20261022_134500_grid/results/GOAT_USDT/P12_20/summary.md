# EMA Hourly Continuation — GOAT/USDT P12_20

**Symbol:** GOAT/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 812 |
| net_profit_factor | 0.3082 |
| net_win_rate | 0.3990 |
| gross_profit_factor | 0.7094 |
| gross_win_rate | 0.4236 |
| sharpe_ratio | -13.4204 |
| sortino_ratio | -7.3628 |
| max_drawdown | 0.9946 |
| cagr | -0.9769 |
| net_avg_win | 13.6730 |
| net_avg_loss | -29.4573 |
| avg_hold_time_bars | 2.7648 |
| exposure | 0.1856 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
