# EMA Hourly Continuation — NIM/USDT P144_200

**Symbol:** NIM/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 186 |
| net_profit_factor | 0.3020 |
| net_win_rate | 0.3172 |
| gross_profit_factor | 0.5337 |
| gross_win_rate | 0.3172 |
| sharpe_ratio | -6.9107 |
| sortino_ratio | -1.8134 |
| max_drawdown | 0.7302 |
| cagr | -0.6022 |
| net_avg_win | 52.8023 |
| net_avg_loss | -81.2258 |
| avg_hold_time_bars | 10.0269 |
| exposure | 0.1541 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
