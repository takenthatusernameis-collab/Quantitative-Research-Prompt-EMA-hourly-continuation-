# EMA Hourly Continuation — HSK/USDT P12_21

**Symbol:** HSK/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 597 |
| net_profit_factor | 0.2498 |
| net_win_rate | 0.3417 |
| gross_profit_factor | 0.7538 |
| gross_win_rate | 0.4121 |
| sharpe_ratio | -14.8820 |
| sortino_ratio | -7.2197 |
| max_drawdown | 0.9958 |
| cagr | -0.9808 |
| net_avg_win | 16.2527 |
| net_avg_loss | -33.7734 |
| avg_hold_time_bars | 4.9246 |
| exposure | 0.2430 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
