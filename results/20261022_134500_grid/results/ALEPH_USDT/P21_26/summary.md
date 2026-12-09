# EMA Hourly Continuation — ALEPH/USDT P21_26

**Symbol:** ALEPH/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 474 |
| net_profit_factor | 0.1743 |
| net_win_rate | 0.3291 |
| gross_profit_factor | 0.5759 |
| gross_win_rate | 0.3966 |
| sharpe_ratio | -13.1050 |
| sortino_ratio | -5.6565 |
| max_drawdown | 0.9862 |
| cagr | -0.9556 |
| net_avg_win | 13.3388 |
| net_avg_loss | -37.5487 |
| avg_hold_time_bars | 3.2152 |
| exposure | 0.1270 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
