# EMA Hourly Continuation — GLMR/USDT P20_34

**Symbol:** GLMR/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 709 |
| net_profit_factor | 0.3655 |
| net_win_rate | 0.3977 |
| gross_profit_factor | 0.8443 |
| gross_win_rate | 0.4175 |
| sharpe_ratio | -11.8029 |
| sortino_ratio | -6.0531 |
| max_drawdown | 0.9852 |
| cagr | -0.9514 |
| net_avg_win | 20.1013 |
| net_avg_loss | -36.3220 |
| avg_hold_time_bars | 2.8237 |
| exposure | 0.1668 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
