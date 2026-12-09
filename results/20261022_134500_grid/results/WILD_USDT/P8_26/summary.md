# EMA Hourly Continuation — WILD/USDT P8_26

**Symbol:** WILD/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 810 |
| net_profit_factor | 0.4685 |
| net_win_rate | 0.4000 |
| gross_profit_factor | 0.7997 |
| gross_win_rate | 0.4049 |
| sharpe_ratio | -10.2592 |
| sortino_ratio | -5.5327 |
| max_drawdown | 0.9761 |
| cagr | -0.9336 |
| net_avg_win | 26.5456 |
| net_avg_loss | -37.7722 |
| avg_hold_time_bars | 4.4086 |
| exposure | 0.2976 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
