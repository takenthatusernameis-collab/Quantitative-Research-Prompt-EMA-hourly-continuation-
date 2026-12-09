# EMA Hourly Continuation — GHX/USDT P34_200

**Symbol:** GHX/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 284 |
| net_profit_factor | 0.3014 |
| net_win_rate | 0.3521 |
| gross_profit_factor | 0.4820 |
| gross_win_rate | 0.3627 |
| sharpe_ratio | -6.8167 |
| sortino_ratio | -2.1967 |
| max_drawdown | 0.7649 |
| cagr | -0.6508 |
| net_avg_win | 32.9401 |
| net_avg_loss | -59.3881 |
| avg_hold_time_bars | 18.9366 |
| exposure | 0.4482 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
