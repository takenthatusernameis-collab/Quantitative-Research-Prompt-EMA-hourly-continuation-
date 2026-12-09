# EMA Hourly Continuation — NIM/USDT P26_34

**Symbol:** NIM/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 576 |
| net_profit_factor | 0.2402 |
| net_win_rate | 0.2778 |
| gross_profit_factor | 0.6734 |
| gross_win_rate | 0.3333 |
| sharpe_ratio | -15.7522 |
| sortino_ratio | -7.5506 |
| max_drawdown | 0.9962 |
| cagr | -0.9817 |
| net_avg_win | 19.6791 |
| net_avg_loss | -31.5115 |
| avg_hold_time_bars | 4.1042 |
| exposure | 0.1954 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
