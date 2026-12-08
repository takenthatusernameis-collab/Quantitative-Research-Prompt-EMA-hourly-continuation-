# EMA Hourly Continuation — BAN/USDT P34_144

**Symbol:** BAN/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 346 |
| net_profit_factor | 0.4232 |
| net_win_rate | 0.4017 |
| gross_profit_factor | 0.7316 |
| gross_win_rate | 0.4277 |
| sharpe_ratio | -6.7684 |
| sortino_ratio | -2.3697 |
| max_drawdown | 0.8112 |
| cagr | -0.6969 |
| net_avg_win | 42.4994 |
| net_avg_loss | -67.4302 |
| avg_hold_time_bars | 13.6965 |
| exposure | 0.3949 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
