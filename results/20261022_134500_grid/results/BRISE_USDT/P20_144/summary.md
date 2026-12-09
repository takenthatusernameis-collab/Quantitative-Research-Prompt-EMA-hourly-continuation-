# EMA Hourly Continuation — BRISE/USDT P20_144

**Symbol:** BRISE/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 450 |
| net_profit_factor | 0.4014 |
| net_win_rate | 0.3422 |
| gross_profit_factor | 0.5855 |
| gross_win_rate | 0.3444 |
| sharpe_ratio | -8.6312 |
| sortino_ratio | -3.5124 |
| max_drawdown | 0.8974 |
| cagr | -0.8074 |
| net_avg_win | 38.9859 |
| net_avg_loss | -50.5286 |
| avg_hold_time_bars | 13.2089 |
| exposure | 0.4953 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
