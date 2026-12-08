# EMA Hourly Continuation — DYM/USDT P55_200

**Symbol:** DYM/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 191 |
| net_profit_factor | 0.7763 |
| net_win_rate | 0.4974 |
| gross_profit_factor | 1.0155 |
| gross_win_rate | 0.5026 |
| sharpe_ratio | -1.5190 |
| sortino_ratio | -0.4063 |
| max_drawdown | 0.3199 |
| cagr | -0.1715 |
| net_avg_win | 82.9932 |
| net_avg_loss | -105.7946 |
| avg_hold_time_bars | 23.7801 |
| exposure | 0.3785 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
