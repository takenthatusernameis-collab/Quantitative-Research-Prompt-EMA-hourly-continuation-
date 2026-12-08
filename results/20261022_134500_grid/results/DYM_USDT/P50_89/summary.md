# EMA Hourly Continuation — DYM/USDT P50_89

**Symbol:** DYM/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 310 |
| net_profit_factor | 0.6961 |
| net_win_rate | 0.5194 |
| gross_profit_factor | 1.1250 |
| gross_win_rate | 0.5258 |
| sharpe_ratio | -2.7805 |
| sortino_ratio | -0.9485 |
| max_drawdown | 0.4786 |
| cagr | -0.3580 |
| net_avg_win | 64.7555 |
| net_avg_loss | -100.5114 |
| avg_hold_time_bars | 6.6677 |
| exposure | 0.1722 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
