# EMA Hourly Continuation — LRC/USDT P12_20

**Symbol:** LRC/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 976 |
| net_profit_factor | 0.2518 |
| net_win_rate | 0.3197 |
| gross_profit_factor | 0.6614 |
| gross_win_rate | 0.3535 |
| sharpe_ratio | -18.7998 |
| sortino_ratio | -11.5117 |
| max_drawdown | 0.9997 |
| cagr | -0.9975 |
| net_avg_win | 10.7843 |
| net_avg_loss | -20.1235 |
| avg_hold_time_bars | 2.4037 |
| exposure | 0.1955 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
