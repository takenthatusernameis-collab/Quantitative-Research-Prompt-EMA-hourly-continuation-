# EMA Hourly Continuation — DAO/USDT P8_89

**Symbol:** DAO/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 665 |
| net_profit_factor | 0.2699 |
| net_win_rate | 0.3173 |
| gross_profit_factor | 0.4777 |
| gross_win_rate | 0.3218 |
| sharpe_ratio | -13.0257 |
| sortino_ratio | -6.4386 |
| max_drawdown | 0.9887 |
| cagr | -0.9602 |
| net_avg_win | 17.3092 |
| net_avg_loss | -29.8048 |
| avg_hold_time_bars | 10.4571 |
| exposure | 0.5795 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
