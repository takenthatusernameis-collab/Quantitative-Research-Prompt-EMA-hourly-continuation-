# EMA Hourly Continuation — VERONA/USDT P26_100

**Symbol:** VERONA/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 304 |
| net_profit_factor | 0.4099 |
| net_win_rate | 0.3816 |
| gross_profit_factor | 0.6238 |
| gross_win_rate | 0.3849 |
| sharpe_ratio | -6.2299 |
| sortino_ratio | -2.0591 |
| max_drawdown | 0.7557 |
| cagr | -0.6350 |
| net_avg_win | 44.8267 |
| net_avg_loss | -67.4733 |
| avg_hold_time_bars | 11.7928 |
| exposure | 0.2988 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
