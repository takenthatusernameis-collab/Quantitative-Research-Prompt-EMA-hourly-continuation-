# EMA Hourly Continuation — TLOS/USDT P144_200

**Symbol:** TLOS/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 110 |
| net_profit_factor | 0.3596 |
| net_win_rate | 0.4273 |
| gross_profit_factor | 0.7822 |
| gross_win_rate | 0.4455 |
| sharpe_ratio | -4.0572 |
| sortino_ratio | -0.8149 |
| max_drawdown | 0.4414 |
| cagr | -0.3422 |
| net_avg_win | 52.1615 |
| net_avg_loss | -108.2039 |
| avg_hold_time_bars | 10.7909 |
| exposure | 0.0989 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
