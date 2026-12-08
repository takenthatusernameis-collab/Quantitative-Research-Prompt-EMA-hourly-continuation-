# EMA Hourly Continuation — CAT/USDT P34_89

**Symbol:** CAT/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 412 |
| net_profit_factor | 0.4910 |
| net_win_rate | 0.4248 |
| gross_profit_factor | 0.8350 |
| gross_win_rate | 0.4466 |
| sharpe_ratio | -6.2954 |
| sortino_ratio | -2.4380 |
| max_drawdown | 0.8009 |
| cagr | -0.6892 |
| net_avg_win | 44.0036 |
| net_avg_loss | -66.1749 |
| avg_hold_time_bars | 6.9223 |
| exposure | 0.2377 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
