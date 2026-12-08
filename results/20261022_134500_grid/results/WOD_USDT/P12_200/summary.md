# EMA Hourly Continuation — WOD/USDT P12_200

**Symbol:** WOD/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 229 |
| net_profit_factor | 0.7001 |
| net_win_rate | 0.4803 |
| gross_profit_factor | 0.9616 |
| gross_win_rate | 0.4891 |
| sharpe_ratio | -2.2267 |
| sortino_ratio | -0.6446 |
| max_drawdown | 0.3566 |
| cagr | -0.2609 |
| net_avg_win | 71.9715 |
| net_avg_loss | -95.0234 |
| avg_hold_time_bars | 37.5852 |
| exposure | 0.7173 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
