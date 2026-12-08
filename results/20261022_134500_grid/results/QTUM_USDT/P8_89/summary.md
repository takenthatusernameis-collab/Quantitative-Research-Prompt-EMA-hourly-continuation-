# EMA Hourly Continuation — QTUM/USDT P8_89

**Symbol:** QTUM/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 267 |
| net_profit_factor | 0.5841 |
| net_win_rate | 0.4682 |
| gross_profit_factor | 0.9395 |
| gross_win_rate | 0.4794 |
| sharpe_ratio | -3.7438 |
| sortino_ratio | -1.1533 |
| max_drawdown | 0.5486 |
| cagr | -0.4314 |
| net_avg_win | 60.4942 |
| net_avg_loss | -91.1741 |
| avg_hold_time_bars | 31.4794 |
| exposure | 0.7004 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
