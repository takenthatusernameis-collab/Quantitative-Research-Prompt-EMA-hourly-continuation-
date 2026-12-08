# EMA Hourly Continuation — MORPHO/USDT P26_200

**Symbol:** MORPHO/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 219 |
| net_profit_factor | 0.6394 |
| net_win_rate | 0.4795 |
| gross_profit_factor | 0.8998 |
| gross_win_rate | 0.4840 |
| sharpe_ratio | -2.4819 |
| sortino_ratio | -0.6969 |
| max_drawdown | 0.4065 |
| cagr | -0.2836 |
| net_avg_win | 61.9466 |
| net_avg_loss | -89.2272 |
| avg_hold_time_bars | 28.3425 |
| exposure | 0.5172 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
