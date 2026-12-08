# EMA Hourly Continuation — C98/USDT P12_89

**Symbol:** C98/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 379 |
| net_profit_factor | 0.5480 |
| net_win_rate | 0.4565 |
| gross_profit_factor | 0.8562 |
| gross_win_rate | 0.4670 |
| sharpe_ratio | -4.5908 |
| sortino_ratio | -1.7042 |
| max_drawdown | 0.6847 |
| cagr | -0.5551 |
| net_avg_win | 46.9724 |
| net_avg_loss | -71.9843 |
| avg_hold_time_bars | 17.5145 |
| exposure | 0.5532 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
