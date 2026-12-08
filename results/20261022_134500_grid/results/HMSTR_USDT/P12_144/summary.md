# EMA Hourly Continuation — HMSTR/USDT P12_144

**Symbol:** HMSTR/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 322 |
| net_profit_factor | 0.5650 |
| net_win_rate | 0.4627 |
| gross_profit_factor | 0.8399 |
| gross_win_rate | 0.4627 |
| sharpe_ratio | -4.1763 |
| sortino_ratio | -1.4227 |
| max_drawdown | 0.6240 |
| cagr | -0.4971 |
| net_avg_win | 53.1669 |
| net_avg_loss | -81.0478 |
| avg_hold_time_bars | 24.2578 |
| exposure | 0.6509 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
