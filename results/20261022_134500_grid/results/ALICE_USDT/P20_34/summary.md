# EMA Hourly Continuation — ALICE/USDT P20_34

**Symbol:** ALICE/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 622 |
| net_profit_factor | 0.3873 |
| net_win_rate | 0.3955 |
| gross_profit_factor | 0.9063 |
| gross_win_rate | 0.4502 |
| sharpe_ratio | -10.8376 |
| sortino_ratio | -5.2357 |
| max_drawdown | 0.9714 |
| cagr | -0.9251 |
| net_avg_win | 24.9586 |
| net_avg_loss | -42.1615 |
| avg_hold_time_bars | 3.0723 |
| exposure | 0.1593 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
