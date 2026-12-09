# EMA Hourly Continuation — LMWR/USDT P12_55

**Symbol:** LMWR/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 617 |
| net_profit_factor | 0.4118 |
| net_win_rate | 0.4198 |
| gross_profit_factor | 0.7602 |
| gross_win_rate | 0.4327 |
| sharpe_ratio | -8.7239 |
| sortino_ratio | -4.1191 |
| max_drawdown | 0.9412 |
| cagr | -0.8673 |
| net_avg_win | 25.3297 |
| net_avg_loss | -44.5021 |
| avg_hold_time_bars | 7.8250 |
| exposure | 0.4023 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
