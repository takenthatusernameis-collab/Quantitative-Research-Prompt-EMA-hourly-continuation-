# EMA Hourly Continuation — CAT/USDT P26_50

**Symbol:** CAT/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 566 |
| net_profit_factor | 0.3942 |
| net_win_rate | 0.3975 |
| gross_profit_factor | 0.7560 |
| gross_win_rate | 0.4170 |
| sharpe_ratio | -9.7562 |
| sortino_ratio | -4.4644 |
| max_drawdown | 0.9535 |
| cagr | -0.8894 |
| net_avg_win | 27.5082 |
| net_avg_loss | -46.0398 |
| avg_hold_time_bars | 3.1113 |
| exposure | 0.1467 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
