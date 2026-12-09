# EMA Hourly Continuation — PRCL/USDT P144_200

**Symbol:** PRCL/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 327 |
| net_profit_factor | 0.4557 |
| net_win_rate | 0.4067 |
| gross_profit_factor | 0.7733 |
| gross_win_rate | 0.4190 |
| sharpe_ratio | -6.7497 |
| sortino_ratio | -2.3148 |
| max_drawdown | 0.8055 |
| cagr | -0.6866 |
| net_avg_win | 50.2743 |
| net_avg_loss | -75.6291 |
| avg_hold_time_bars | 4.7125 |
| exposure | 0.1274 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
