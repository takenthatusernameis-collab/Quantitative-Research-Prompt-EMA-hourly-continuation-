# EMA Hourly Continuation — KRL/USDT P34_55

**Symbol:** KRL/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 261 |
| net_profit_factor | 0.1384 |
| net_win_rate | 0.2759 |
| gross_profit_factor | 0.7334 |
| gross_win_rate | 0.4176 |
| sharpe_ratio | -11.7051 |
| sortino_ratio | -4.0684 |
| max_drawdown | 0.9562 |
| cagr | -0.8981 |
| net_avg_win | 21.3286 |
| net_avg_loss | -58.7165 |
| avg_hold_time_bars | 8.6475 |
| exposure | 0.1881 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
