# EMA Hourly Continuation — HSK/USDT P50_89

**Symbol:** HSK/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 311 |
| net_profit_factor | 0.2782 |
| net_win_rate | 0.3473 |
| gross_profit_factor | 0.6647 |
| gross_win_rate | 0.3987 |
| sharpe_ratio | -9.3747 |
| sortino_ratio | -3.2203 |
| max_drawdown | 0.9046 |
| cagr | -0.8129 |
| net_avg_win | 32.1535 |
| net_avg_loss | -61.4997 |
| avg_hold_time_bars | 6.7138 |
| exposure | 0.1726 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
