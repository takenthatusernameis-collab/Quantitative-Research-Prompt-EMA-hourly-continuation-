# EMA Hourly Continuation — PONKE/USDT P8_200

**Symbol:** PONKE/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 235 |
| net_profit_factor | 0.6370 |
| net_win_rate | 0.4681 |
| gross_profit_factor | 0.8955 |
| gross_win_rate | 0.4681 |
| sharpe_ratio | -3.0376 |
| sortino_ratio | -0.8853 |
| max_drawdown | 0.4688 |
| cagr | -0.3431 |
| net_avg_win | 70.2385 |
| net_avg_loss | -97.0272 |
| avg_hold_time_bars | 41.7574 |
| exposure | 0.8111 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
