# EMA Hourly Continuation — HMSTR/USDT P55_89

**Symbol:** HMSTR/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 396 |
| net_profit_factor | 0.4295 |
| net_win_rate | 0.4571 |
| gross_profit_factor | 0.8919 |
| gross_win_rate | 0.4621 |
| sharpe_ratio | -7.1234 |
| sortino_ratio | -2.6868 |
| max_drawdown | 0.8550 |
| cagr | -0.7466 |
| net_avg_win | 35.2515 |
| net_avg_loss | -69.0929 |
| avg_hold_time_bars | 3.9015 |
| exposure | 0.1288 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
