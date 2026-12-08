# EMA Hourly Continuation — LYX/USDT P26_34

**Symbol:** LYX/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 680 |
| net_profit_factor | 0.2317 |
| net_win_rate | 0.2971 |
| gross_profit_factor | 0.5002 |
| gross_win_rate | 0.3294 |
| sharpe_ratio | -15.4009 |
| sortino_ratio | -7.8061 |
| max_drawdown | 0.9964 |
| cagr | -0.9832 |
| net_avg_win | 14.8773 |
| net_avg_loss | -27.1302 |
| avg_hold_time_bars | 2.6426 |
| exposure | 0.1497 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
