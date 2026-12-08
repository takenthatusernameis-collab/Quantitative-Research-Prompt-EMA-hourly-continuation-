# EMA Hourly Continuation — XAVA/USDT P34_100

**Symbol:** XAVA/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 275 |
| net_profit_factor | 0.3008 |
| net_win_rate | 0.3964 |
| gross_profit_factor | 0.6809 |
| gross_win_rate | 0.4145 |
| sharpe_ratio | -7.2400 |
| sortino_ratio | -2.2920 |
| max_drawdown | 0.8086 |
| cagr | -0.7009 |
| net_avg_win | 31.9081 |
| net_avg_loss | -69.6629 |
| avg_hold_time_bars | 11.9891 |
| exposure | 0.2747 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
