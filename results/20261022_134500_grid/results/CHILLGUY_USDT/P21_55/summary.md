# EMA Hourly Continuation — CHILLGUY/USDT P21_55

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 507 |
| net_profit_factor | 0.5218 |
| net_win_rate | 0.4497 |
| gross_profit_factor | 0.8362 |
| gross_win_rate | 0.4615 |
| sharpe_ratio | -6.0303 |
| sortino_ratio | -2.5773 |
| max_drawdown | 0.8231 |
| cagr | -0.7130 |
| net_avg_win | 39.1995 |
| net_avg_loss | -61.3935 |
| avg_hold_time_bars | 5.4122 |
| exposure | 0.2287 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
