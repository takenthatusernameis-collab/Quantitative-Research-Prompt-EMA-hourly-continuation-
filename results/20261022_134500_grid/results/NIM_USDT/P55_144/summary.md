# EMA Hourly Continuation — NIM/USDT P55_144

**Symbol:** NIM/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 213 |
| net_profit_factor | 0.3253 |
| net_win_rate | 0.3333 |
| gross_profit_factor | 0.5257 |
| gross_win_rate | 0.3427 |
| sharpe_ratio | -6.5187 |
| sortino_ratio | -1.8019 |
| max_drawdown | 0.7187 |
| cagr | -0.5947 |
| net_avg_win | 48.4058 |
| net_avg_loss | -74.3908 |
| avg_hold_time_bars | 15.1549 |
| exposure | 0.2668 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
