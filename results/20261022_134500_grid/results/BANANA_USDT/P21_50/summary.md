# EMA Hourly Continuation — BANANA/USDT P21_50

**Symbol:** BANANA/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 541 |
| net_profit_factor | 0.5011 |
| net_win_rate | 0.4362 |
| gross_profit_factor | 0.9121 |
| gross_win_rate | 0.4584 |
| sharpe_ratio | -7.7079 |
| sortino_ratio | -3.4057 |
| max_drawdown | 0.9033 |
| cagr | -0.8127 |
| net_avg_win | 38.3526 |
| net_avg_loss | -59.2173 |
| avg_hold_time_bars | 5.2458 |
| exposure | 0.2346 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
