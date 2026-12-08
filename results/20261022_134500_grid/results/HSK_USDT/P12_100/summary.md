# EMA Hourly Continuation — HSK/USDT P12_100

**Symbol:** HSK/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 318 |
| net_profit_factor | 0.4672 |
| net_win_rate | 0.4340 |
| gross_profit_factor | 0.8226 |
| gross_win_rate | 0.4591 |
| sharpe_ratio | -5.6532 |
| sortino_ratio | -1.8750 |
| max_drawdown | 0.7388 |
| cagr | -0.6173 |
| net_avg_win | 46.6791 |
| net_avg_loss | -76.5976 |
| avg_hold_time_bars | 21.4906 |
| exposure | 0.5649 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
