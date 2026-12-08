# EMA Hourly Continuation — QTUM/USDT P8_100

**Symbol:** QTUM/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 244 |
| net_profit_factor | 0.6021 |
| net_win_rate | 0.4631 |
| gross_profit_factor | 0.9328 |
| gross_win_rate | 0.4795 |
| sharpe_ratio | -3.3134 |
| sortino_ratio | -0.9788 |
| max_drawdown | 0.4826 |
| cagr | -0.3760 |
| net_avg_win | 63.7236 |
| net_avg_loss | -91.2957 |
| avg_hold_time_bars | 35.5902 |
| exposure | 0.7237 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
