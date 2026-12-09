# EMA Hourly Continuation — NIM/USDT P8_55

**Symbol:** NIM/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 515 |
| net_profit_factor | 0.4746 |
| net_win_rate | 0.4136 |
| gross_profit_factor | 0.7523 |
| gross_win_rate | 0.4252 |
| sharpe_ratio | -7.4013 |
| sortino_ratio | -3.1952 |
| max_drawdown | 0.8837 |
| cagr | -0.7860 |
| net_avg_win | 37.3684 |
| net_avg_loss | -55.5316 |
| avg_hold_time_bars | 13.3592 |
| exposure | 0.5686 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
