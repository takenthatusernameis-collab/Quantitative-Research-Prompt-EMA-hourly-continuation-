# EMA Hourly Continuation — FORT/USDT P21_144

**Symbol:** FORT/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 358 |
| net_profit_factor | 0.5284 |
| net_win_rate | 0.4302 |
| gross_profit_factor | 0.7755 |
| gross_win_rate | 0.4330 |
| sharpe_ratio | -5.0007 |
| sortino_ratio | -1.7868 |
| max_drawdown | 0.7005 |
| cagr | -0.5748 |
| net_avg_win | 50.4246 |
| net_avg_loss | -72.0351 |
| avg_hold_time_bars | 14.4804 |
| exposure | 0.4285 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
