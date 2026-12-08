# EMA Hourly Continuation — HSK/USDT P8_34

**Symbol:** HSK/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 557 |
| net_profit_factor | 0.3760 |
| net_win_rate | 0.4022 |
| gross_profit_factor | 0.7821 |
| gross_win_rate | 0.4381 |
| sharpe_ratio | -10.6229 |
| sortino_ratio | -4.7761 |
| max_drawdown | 0.9697 |
| cagr | -0.9172 |
| net_avg_win | 26.0414 |
| net_avg_loss | -46.5842 |
| avg_hold_time_bars | 8.6804 |
| exposure | 0.3997 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
