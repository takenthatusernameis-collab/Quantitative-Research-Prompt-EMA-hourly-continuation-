# EMA Hourly Continuation — LUMIA/USDT P20_89

**Symbol:** LUMIA/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 413 |
| net_profit_factor | 0.6851 |
| net_win_rate | 0.5133 |
| gross_profit_factor | 1.0506 |
| gross_win_rate | 0.5230 |
| sharpe_ratio | -2.8253 |
| sortino_ratio | -1.0921 |
| max_drawdown | 0.5495 |
| cagr | -0.4046 |
| net_avg_win | 52.4805 |
| net_avg_loss | -80.7954 |
| avg_hold_time_bars | 11.7554 |
| exposure | 0.4013 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
