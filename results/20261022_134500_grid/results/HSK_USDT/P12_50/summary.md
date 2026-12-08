# EMA Hourly Continuation — HSK/USDT P12_50

**Symbol:** HSK/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 494 |
| net_profit_factor | 0.3903 |
| net_win_rate | 0.3806 |
| gross_profit_factor | 0.7678 |
| gross_win_rate | 0.4332 |
| sharpe_ratio | -9.8364 |
| sortino_ratio | -4.1602 |
| max_drawdown | 0.9501 |
| cagr | -0.8821 |
| net_avg_win | 32.2668 |
| net_avg_loss | -50.7978 |
| avg_hold_time_bars | 9.4555 |
| exposure | 0.3861 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
