# EMA Hourly Continuation — ACT/USDT P55_200

**Symbol:** ACT/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 181 |
| net_profit_factor | 0.6963 |
| net_win_rate | 0.4917 |
| gross_profit_factor | 0.9494 |
| gross_win_rate | 0.4917 |
| sharpe_ratio | -1.9824 |
| sortino_ratio | -0.5077 |
| max_drawdown | 0.3605 |
| cagr | -0.2157 |
| net_avg_win | 72.9435 |
| net_avg_loss | -101.3392 |
| avg_hold_time_bars | 26.7182 |
| exposure | 0.4030 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
