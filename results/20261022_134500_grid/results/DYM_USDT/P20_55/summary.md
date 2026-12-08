# EMA Hourly Continuation — DYM/USDT P20_55

**Symbol:** DYM/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 462 |
| net_profit_factor | 0.6395 |
| net_win_rate | 0.5152 |
| gross_profit_factor | 1.0891 |
| gross_win_rate | 0.5238 |
| sharpe_ratio | -3.8095 |
| sortino_ratio | -1.5739 |
| max_drawdown | 0.6472 |
| cagr | -0.5220 |
| net_avg_win | 47.4147 |
| net_avg_loss | -78.7773 |
| avg_hold_time_bars | 7.1407 |
| exposure | 0.2749 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
