# EMA Hourly Continuation — NIM/USDT P26_55

**Symbol:** NIM/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 460 |
| net_profit_factor | 0.3445 |
| net_win_rate | 0.3435 |
| gross_profit_factor | 0.6535 |
| gross_win_rate | 0.3674 |
| sharpe_ratio | -11.0009 |
| sortino_ratio | -4.5585 |
| max_drawdown | 0.9615 |
| cagr | -0.9044 |
| net_avg_win | 31.9609 |
| net_avg_loss | -48.5405 |
| avg_hold_time_bars | 7.4391 |
| exposure | 0.2828 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
