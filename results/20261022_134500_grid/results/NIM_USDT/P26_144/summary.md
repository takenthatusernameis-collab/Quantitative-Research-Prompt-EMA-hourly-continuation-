# EMA Hourly Continuation — NIM/USDT P26_144

**Symbol:** NIM/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 230 |
| net_profit_factor | 0.4824 |
| net_win_rate | 0.4000 |
| gross_profit_factor | 0.7022 |
| gross_win_rate | 0.4087 |
| sharpe_ratio | -4.6585 |
| sortino_ratio | -1.3311 |
| max_drawdown | 0.5990 |
| cagr | -0.4726 |
| net_avg_win | 59.4493 |
| net_avg_loss | -82.1495 |
| avg_hold_time_bars | 27.6391 |
| exposure | 0.5254 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
