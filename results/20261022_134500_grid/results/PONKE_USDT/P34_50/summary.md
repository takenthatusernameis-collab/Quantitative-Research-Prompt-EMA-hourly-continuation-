# EMA Hourly Continuation — PONKE/USDT P34_50

**Symbol:** PONKE/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 611 |
| net_profit_factor | 0.3275 |
| net_win_rate | 0.3682 |
| gross_profit_factor | 0.7621 |
| gross_win_rate | 0.3912 |
| sharpe_ratio | -11.9968 |
| sortino_ratio | -5.6942 |
| max_drawdown | 0.9814 |
| cagr | -0.9439 |
| net_avg_win | 21.2429 |
| net_avg_loss | -37.8039 |
| avg_hold_time_bars | 2.4894 |
| exposure | 0.1257 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
