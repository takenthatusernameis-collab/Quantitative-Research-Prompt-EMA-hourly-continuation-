# EMA Hourly Continuation — VERONA/USDT P20_21

**Symbol:** VERONA/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 481 |
| net_profit_factor | 0.1816 |
| net_win_rate | 0.3015 |
| gross_profit_factor | 0.6831 |
| gross_win_rate | 0.3867 |
| sharpe_ratio | -14.6845 |
| sortino_ratio | -6.5382 |
| max_drawdown | 0.9938 |
| cagr | -0.9753 |
| net_avg_win | 15.2089 |
| net_avg_loss | -36.1378 |
| avg_hold_time_bars | 2.6965 |
| exposure | 0.1081 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
