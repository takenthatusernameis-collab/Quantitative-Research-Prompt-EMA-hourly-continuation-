# EMA Hourly Continuation — LMWR/USDT P12_26

**Symbol:** LMWR/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 817 |
| net_profit_factor | 0.3309 |
| net_win_rate | 0.3672 |
| gross_profit_factor | 0.7636 |
| gross_win_rate | 0.3966 |
| sharpe_ratio | -14.4555 |
| sortino_ratio | -7.9655 |
| max_drawdown | 0.9965 |
| cagr | -0.9839 |
| net_avg_win | 16.4262 |
| net_avg_loss | -28.8065 |
| avg_hold_time_bars | 3.5716 |
| exposure | 0.2432 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
