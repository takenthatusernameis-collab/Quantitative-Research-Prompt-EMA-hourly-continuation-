# EMA Hourly Continuation — ALICE/USDT P12_21

**Symbol:** ALICE/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 790 |
| net_profit_factor | 0.3606 |
| net_win_rate | 0.3823 |
| gross_profit_factor | 0.8167 |
| gross_win_rate | 0.4228 |
| sharpe_ratio | -13.3735 |
| sortino_ratio | -7.2726 |
| max_drawdown | 0.9935 |
| cagr | -0.9742 |
| net_avg_win | 18.5461 |
| net_avg_loss | -31.8326 |
| avg_hold_time_bars | 2.5924 |
| exposure | 0.1707 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
