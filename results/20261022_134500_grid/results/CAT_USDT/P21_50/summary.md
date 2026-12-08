# EMA Hourly Continuation — CAT/USDT P21_50

**Symbol:** CAT/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 595 |
| net_profit_factor | 0.4027 |
| net_win_rate | 0.4017 |
| gross_profit_factor | 0.7116 |
| gross_win_rate | 0.4218 |
| sharpe_ratio | -9.2128 |
| sortino_ratio | -4.3022 |
| max_drawdown | 0.9459 |
| cagr | -0.8773 |
| net_avg_win | 26.6166 |
| net_avg_loss | -44.3714 |
| avg_hold_time_bars | 3.9412 |
| exposure | 0.1954 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
