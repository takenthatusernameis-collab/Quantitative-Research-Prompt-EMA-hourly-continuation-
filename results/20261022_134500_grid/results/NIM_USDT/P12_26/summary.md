# EMA Hourly Continuation — NIM/USDT P12_26

**Symbol:** NIM/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 749 |
| net_profit_factor | 0.2742 |
| net_win_rate | 0.3017 |
| gross_profit_factor | 0.6354 |
| gross_win_rate | 0.3311 |
| sharpe_ratio | -16.4517 |
| sortino_ratio | -8.8065 |
| max_drawdown | 0.9984 |
| cagr | -0.9899 |
| net_avg_win | 16.6858 |
| net_avg_loss | -26.2973 |
| avg_hold_time_bars | 4.8611 |
| exposure | 0.3009 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
