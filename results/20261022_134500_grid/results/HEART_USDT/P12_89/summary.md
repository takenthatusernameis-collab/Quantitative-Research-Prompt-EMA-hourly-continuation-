# EMA Hourly Continuation — HEART/USDT P12_89

**Symbol:** HEART/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 601 |
| net_profit_factor | 0.6032 |
| net_win_rate | 0.4725 |
| gross_profit_factor | 0.8685 |
| gross_win_rate | 0.4742 |
| sharpe_ratio | -3.6612 |
| sortino_ratio | -1.2520 |
| max_drawdown | 0.7932 |
| cagr | -0.4582 |
| net_avg_win | 42.0327 |
| net_avg_loss | -62.4331 |
| avg_hold_time_bars | 18.8785 |
| exposure | 0.5157 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
