# EMA Hourly Continuation — DYM/USDT P34_55

**Symbol:** DYM/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 417 |
| net_profit_factor | 0.5790 |
| net_win_rate | 0.5252 |
| gross_profit_factor | 1.1923 |
| gross_win_rate | 0.5420 |
| sharpe_ratio | -4.4727 |
| sortino_ratio | -1.7495 |
| max_drawdown | 0.6885 |
| cagr | -0.5668 |
| net_avg_win | 42.8304 |
| net_avg_loss | -81.8220 |
| avg_hold_time_bars | 4.5444 |
| exposure | 0.1579 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
