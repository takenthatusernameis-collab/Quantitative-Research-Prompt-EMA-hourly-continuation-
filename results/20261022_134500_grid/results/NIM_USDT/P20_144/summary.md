# EMA Hourly Continuation — NIM/USDT P20_144

**Symbol:** NIM/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 243 |
| net_profit_factor | 0.4882 |
| net_win_rate | 0.4156 |
| gross_profit_factor | 0.7253 |
| gross_win_rate | 0.4239 |
| sharpe_ratio | -4.5202 |
| sortino_ratio | -1.3255 |
| max_drawdown | 0.6006 |
| cagr | -0.4742 |
| net_avg_win | 55.5629 |
| net_avg_loss | -80.9556 |
| avg_hold_time_bars | 29.0947 |
| exposure | 0.5843 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
