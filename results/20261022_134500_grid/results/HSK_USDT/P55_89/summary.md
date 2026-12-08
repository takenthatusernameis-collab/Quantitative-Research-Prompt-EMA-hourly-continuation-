# EMA Hourly Continuation — HSK/USDT P55_89

**Symbol:** HSK/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 312 |
| net_profit_factor | 0.2531 |
| net_win_rate | 0.3429 |
| gross_profit_factor | 0.6776 |
| gross_win_rate | 0.4006 |
| sharpe_ratio | -9.8344 |
| sortino_ratio | -3.4066 |
| max_drawdown | 0.9185 |
| cagr | -0.8331 |
| net_avg_win | 29.0002 |
| net_avg_loss | -59.8000 |
| avg_hold_time_bars | 5.8750 |
| exposure | 0.1515 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
