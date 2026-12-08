# EMA Hourly Continuation — HSK/USDT P21_89

**Symbol:** HSK/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 383 |
| net_profit_factor | 0.3793 |
| net_win_rate | 0.3995 |
| gross_profit_factor | 0.7222 |
| gross_win_rate | 0.4256 |
| sharpe_ratio | -7.9313 |
| sortino_ratio | -2.9294 |
| max_drawdown | 0.8771 |
| cagr | -0.7749 |
| net_avg_win | 34.8469 |
| net_avg_loss | -61.1131 |
| avg_hold_time_bars | 12.0313 |
| exposure | 0.3809 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
