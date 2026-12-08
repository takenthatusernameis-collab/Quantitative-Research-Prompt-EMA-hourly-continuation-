# EMA Hourly Continuation — DYM/USDT P8_200

**Symbol:** DYM/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 242 |
| net_profit_factor | 0.6725 |
| net_win_rate | 0.4835 |
| gross_profit_factor | 0.9483 |
| gross_win_rate | 0.4917 |
| sharpe_ratio | -2.4521 |
| sortino_ratio | -0.7236 |
| max_drawdown | 0.4120 |
| cagr | -0.2928 |
| net_avg_win | 66.3079 |
| net_avg_loss | -92.2948 |
| avg_hold_time_bars | 37.6322 |
| exposure | 0.7589 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
