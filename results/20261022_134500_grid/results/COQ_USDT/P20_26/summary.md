# EMA Hourly Continuation — COQ/USDT P20_26

**Symbol:** COQ/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 742 |
| net_profit_factor | 0.2866 |
| net_win_rate | 0.2965 |
| gross_profit_factor | 0.6744 |
| gross_win_rate | 0.3046 |
| sharpe_ratio | -16.5560 |
| sortino_ratio | -8.8829 |
| max_drawdown | 0.9980 |
| cagr | -0.9894 |
| net_avg_win | 18.2226 |
| net_avg_loss | -26.7995 |
| avg_hold_time_bars | 1.9151 |
| exposure | 0.1184 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
