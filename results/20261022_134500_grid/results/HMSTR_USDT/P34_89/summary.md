# EMA Hourly Continuation — HMSTR/USDT P34_89

**Symbol:** HMSTR/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 426 |
| net_profit_factor | 0.4899 |
| net_win_rate | 0.4531 |
| gross_profit_factor | 0.8876 |
| gross_win_rate | 0.4671 |
| sharpe_ratio | -6.3354 |
| sortino_ratio | -2.4647 |
| max_drawdown | 0.8240 |
| cagr | -0.7118 |
| net_avg_win | 40.7074 |
| net_avg_loss | -68.8296 |
| avg_hold_time_bars | 6.5399 |
| exposure | 0.2322 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
