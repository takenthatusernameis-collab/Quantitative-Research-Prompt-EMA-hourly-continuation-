# EMA Hourly Continuation — SCR/USDT P12_200

**Symbol:** SCR/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 259 |
| net_profit_factor | 0.6617 |
| net_win_rate | 0.4826 |
| gross_profit_factor | 0.9191 |
| gross_win_rate | 0.4865 |
| sharpe_ratio | -2.6633 |
| sortino_ratio | -0.8167 |
| max_drawdown | 0.4208 |
| cagr | -0.3239 |
| net_avg_win | 64.9396 |
| net_avg_loss | -91.5522 |
| avg_hold_time_bars | 30.7683 |
| exposure | 0.6641 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
