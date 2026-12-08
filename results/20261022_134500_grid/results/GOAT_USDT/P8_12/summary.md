# EMA Hourly Continuation — GOAT/USDT P8_12

**Symbol:** GOAT/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 967 |
| net_profit_factor | 0.2164 |
| net_win_rate | 0.3599 |
| gross_profit_factor | 0.6586 |
| gross_win_rate | 0.4230 |
| sharpe_ratio | -16.7780 |
| sortino_ratio | -10.1831 |
| max_drawdown | 0.9993 |
| cagr | -0.9944 |
| net_avg_win | 7.9296 |
| net_avg_loss | -20.6007 |
| avg_hold_time_bars | 2.2678 |
| exposure | 0.1813 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
