# EMA Hourly Continuation — HSK/USDT P20_144

**Symbol:** HSK/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 279 |
| net_profit_factor | 0.3873 |
| net_win_rate | 0.3907 |
| gross_profit_factor | 0.6535 |
| gross_win_rate | 0.4050 |
| sharpe_ratio | -6.2629 |
| sortino_ratio | -1.9781 |
| max_drawdown | 0.7468 |
| cagr | -0.6244 |
| net_avg_win | 42.9936 |
| net_avg_loss | -71.1714 |
| avg_hold_time_bars | 22.1183 |
| exposure | 0.5101 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
