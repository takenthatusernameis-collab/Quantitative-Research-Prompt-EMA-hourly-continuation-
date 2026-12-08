# EMA Hourly Continuation — AGI/USDT P12_100

**Symbol:** AGI/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 327 |
| net_profit_factor | 0.6083 |
| net_win_rate | 0.4557 |
| gross_profit_factor | 0.8884 |
| gross_win_rate | 0.4587 |
| sharpe_ratio | -3.9468 |
| sortino_ratio | -1.3584 |
| max_drawdown | 0.5945 |
| cagr | -0.4741 |
| net_avg_win | 61.0071 |
| net_avg_loss | -83.9493 |
| avg_hold_time_bars | 21.4312 |
| exposure | 0.5840 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
