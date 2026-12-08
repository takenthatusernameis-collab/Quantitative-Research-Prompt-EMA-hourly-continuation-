# EMA Hourly Continuation — DYM/USDT P20_100

**Symbol:** DYM/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 330 |
| net_profit_factor | 0.6783 |
| net_win_rate | 0.4939 |
| gross_profit_factor | 1.0210 |
| gross_win_rate | 0.5061 |
| sharpe_ratio | -2.9565 |
| sortino_ratio | -1.0240 |
| max_drawdown | 0.4921 |
| cagr | -0.3862 |
| net_avg_win | 63.0632 |
| net_avg_loss | -90.7445 |
| avg_hold_time_bars | 16.2636 |
| exposure | 0.4472 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
