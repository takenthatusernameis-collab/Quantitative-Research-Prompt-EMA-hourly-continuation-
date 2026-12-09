# EMA Hourly Continuation — NIM/USDT P21_144

**Symbol:** NIM/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 244 |
| net_profit_factor | 0.5037 |
| net_win_rate | 0.4262 |
| gross_profit_factor | 0.7627 |
| gross_win_rate | 0.4344 |
| sharpe_ratio | -4.3725 |
| sortino_ratio | -1.2810 |
| max_drawdown | 0.5917 |
| cagr | -0.4656 |
| net_avg_win | 56.5274 |
| net_avg_loss | -83.3590 |
| avg_hold_time_bars | 28.4754 |
| exposure | 0.5743 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
