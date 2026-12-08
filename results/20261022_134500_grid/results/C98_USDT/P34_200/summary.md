# EMA Hourly Continuation — C98/USDT P34_200

**Symbol:** C98/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 224 |
| net_profit_factor | 0.7297 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.0188 |
| gross_win_rate | 0.5045 |
| sharpe_ratio | -1.9644 |
| sortino_ratio | -0.5660 |
| max_drawdown | 0.3652 |
| cagr | -0.2327 |
| net_avg_win | 73.3261 |
| net_avg_loss | -100.4941 |
| avg_hold_time_bars | 26.8125 |
| exposure | 0.5005 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
