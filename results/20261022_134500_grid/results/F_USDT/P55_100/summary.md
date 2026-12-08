# EMA Hourly Continuation — F/USDT P55_100

**Symbol:** F/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 352 |
| net_profit_factor | 0.4828 |
| net_win_rate | 0.4233 |
| gross_profit_factor | 0.8492 |
| gross_win_rate | 0.4432 |
| sharpe_ratio | -6.4159 |
| sortino_ratio | -2.3108 |
| max_drawdown | 0.7869 |
| cagr | -0.6747 |
| net_avg_win | 49.1872 |
| net_avg_loss | -74.7831 |
| avg_hold_time_bars | 6.2386 |
| exposure | 0.1830 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
