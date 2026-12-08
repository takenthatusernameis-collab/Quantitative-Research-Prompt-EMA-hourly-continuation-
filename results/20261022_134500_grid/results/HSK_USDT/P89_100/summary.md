# EMA Hourly Continuation — HSK/USDT P89_100

**Symbol:** HSK/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 279 |
| net_profit_factor | 0.2070 |
| net_win_rate | 0.2832 |
| gross_profit_factor | 0.7829 |
| gross_win_rate | 0.3835 |
| sharpe_ratio | -11.3908 |
| sortino_ratio | -3.9074 |
| max_drawdown | 0.9523 |
| cagr | -0.8889 |
| net_avg_win | 31.4589 |
| net_avg_loss | -60.0193 |
| avg_hold_time_bars | 4.4982 |
| exposure | 0.1037 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
