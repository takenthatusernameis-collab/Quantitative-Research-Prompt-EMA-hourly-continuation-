# EMA Hourly Continuation — DAO/USDT P34_200

**Symbol:** DAO/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 325 |
| net_profit_factor | 0.2451 |
| net_win_rate | 0.3138 |
| gross_profit_factor | 0.3892 |
| gross_win_rate | 0.3231 |
| sharpe_ratio | -8.3772 |
| sortino_ratio | -2.9042 |
| max_drawdown | 0.8594 |
| cagr | -0.7530 |
| net_avg_win | 27.1472 |
| net_avg_loss | -50.6567 |
| avg_hold_time_bars | 18.0554 |
| exposure | 0.4890 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
