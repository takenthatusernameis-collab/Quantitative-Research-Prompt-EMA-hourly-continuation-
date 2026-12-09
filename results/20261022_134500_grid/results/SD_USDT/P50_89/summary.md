# EMA Hourly Continuation — SD/USDT P50_89

**Symbol:** SD/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 362 |
| net_profit_factor | 0.3557 |
| net_win_rate | 0.3867 |
| gross_profit_factor | 0.6297 |
| gross_win_rate | 0.3923 |
| sharpe_ratio | -7.5686 |
| sortino_ratio | -2.7430 |
| max_drawdown | 0.8487 |
| cagr | -0.7362 |
| net_avg_win | 33.1759 |
| net_avg_loss | -58.8140 |
| avg_hold_time_bars | 6.6160 |
| exposure | 0.1980 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
