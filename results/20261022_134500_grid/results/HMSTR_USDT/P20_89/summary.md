# EMA Hourly Continuation — HMSTR/USDT P20_89

**Symbol:** HMSTR/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 403 |
| net_profit_factor | 0.5165 |
| net_win_rate | 0.4591 |
| gross_profit_factor | 0.8744 |
| gross_win_rate | 0.4739 |
| sharpe_ratio | -5.3872 |
| sortino_ratio | -2.0482 |
| max_drawdown | 0.7697 |
| cagr | -0.6362 |
| net_avg_win | 43.2860 |
| net_avg_loss | -71.1214 |
| avg_hold_time_bars | 12.4194 |
| exposure | 0.4171 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
