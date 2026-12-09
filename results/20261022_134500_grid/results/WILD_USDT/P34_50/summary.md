# EMA Hourly Continuation — WILD/USDT P34_50

**Symbol:** WILD/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 454 |
| net_profit_factor | 0.4287 |
| net_win_rate | 0.4075 |
| gross_profit_factor | 0.8232 |
| gross_win_rate | 0.4207 |
| sharpe_ratio | -8.0386 |
| sortino_ratio | -3.2651 |
| max_drawdown | 0.8962 |
| cagr | -0.8009 |
| net_avg_win | 36.1132 |
| net_avg_loss | -57.9350 |
| avg_hold_time_bars | 4.0088 |
| exposure | 0.1517 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
