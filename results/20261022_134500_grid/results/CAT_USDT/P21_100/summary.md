# EMA Hourly Continuation — CAT/USDT P21_100

**Symbol:** CAT/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 405 |
| net_profit_factor | 0.5115 |
| net_win_rate | 0.4247 |
| gross_profit_factor | 0.7679 |
| gross_win_rate | 0.4296 |
| sharpe_ratio | -5.8503 |
| sortino_ratio | -2.2575 |
| max_drawdown | 0.7722 |
| cagr | -0.6555 |
| net_avg_win | 46.7310 |
| net_avg_loss | -67.4429 |
| avg_hold_time_bars | 12.3407 |
| exposure | 0.4165 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
