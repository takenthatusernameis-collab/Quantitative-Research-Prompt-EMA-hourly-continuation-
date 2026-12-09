# EMA Hourly Continuation — PRCL/USDT P20_21

**Symbol:** PRCL/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 699 |
| net_profit_factor | 0.2435 |
| net_win_rate | 0.3190 |
| gross_profit_factor | 0.7951 |
| gross_win_rate | 0.3991 |
| sharpe_ratio | -16.1141 |
| sortino_ratio | -8.4259 |
| max_drawdown | 0.9982 |
| cagr | -0.9896 |
| net_avg_win | 14.4106 |
| net_avg_loss | -27.7213 |
| avg_hold_time_bars | 1.9671 |
| exposure | 0.1136 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
