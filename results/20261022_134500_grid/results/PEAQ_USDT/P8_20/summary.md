# EMA Hourly Continuation — PEAQ/USDT P8_20

**Symbol:** PEAQ/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 853 |
| net_profit_factor | 0.4982 |
| net_win_rate | 0.4467 |
| gross_profit_factor | 0.9264 |
| gross_win_rate | 0.4619 |
| sharpe_ratio | -9.6704 |
| sortino_ratio | -5.3773 |
| max_drawdown | 0.9763 |
| cagr | -0.9302 |
| net_avg_win | 25.3766 |
| net_avg_loss | -41.1176 |
| avg_hold_time_bars | 3.3423 |
| exposure | 0.2376 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
