# EMA Hourly Continuation — NIM/USDT P12_144

**Symbol:** NIM/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 261 |
| net_profit_factor | 0.4602 |
| net_win_rate | 0.3946 |
| gross_profit_factor | 0.6765 |
| gross_win_rate | 0.3985 |
| sharpe_ratio | -5.2589 |
| sortino_ratio | -1.5971 |
| max_drawdown | 0.6752 |
| cagr | -0.5435 |
| net_avg_win | 54.7373 |
| net_avg_loss | -77.5455 |
| avg_hold_time_bars | 32.2031 |
| exposure | 0.6947 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
