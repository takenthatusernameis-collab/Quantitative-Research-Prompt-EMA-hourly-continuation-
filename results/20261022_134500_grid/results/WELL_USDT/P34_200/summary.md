# EMA Hourly Continuation — WELL/USDT P34_200

**Symbol:** WELL/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 208 |
| net_profit_factor | 0.7010 |
| net_win_rate | 0.4856 |
| gross_profit_factor | 0.9537 |
| gross_win_rate | 0.4856 |
| sharpe_ratio | -2.2371 |
| sortino_ratio | -0.6222 |
| max_drawdown | 0.3829 |
| cagr | -0.2525 |
| net_avg_win | 76.3127 |
| net_avg_loss | -102.7557 |
| avg_hold_time_bars | 26.0673 |
| exposure | 0.4518 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
