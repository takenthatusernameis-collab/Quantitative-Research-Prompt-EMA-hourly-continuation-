# EMA Hourly Continuation — KAIA/USDT P34_200

**Symbol:** KAIA/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 242 |
| net_profit_factor | 0.4857 |
| net_win_rate | 0.4504 |
| gross_profit_factor | 0.8751 |
| gross_win_rate | 0.4628 |
| sharpe_ratio | -4.5995 |
| sortino_ratio | -1.3421 |
| max_drawdown | 0.6105 |
| cagr | -0.4884 |
| net_avg_win | 52.3012 |
| net_avg_loss | -88.2579 |
| avg_hold_time_bars | 25.2273 |
| exposure | 0.5046 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
