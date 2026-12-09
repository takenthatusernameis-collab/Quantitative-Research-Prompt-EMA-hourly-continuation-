# EMA Hourly Continuation — NIM/USDT P8_89

**Symbol:** NIM/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 344 |
| net_profit_factor | 0.4887 |
| net_win_rate | 0.4041 |
| gross_profit_factor | 0.7331 |
| gross_win_rate | 0.4099 |
| sharpe_ratio | -5.8257 |
| sortino_ratio | -2.0420 |
| max_drawdown | 0.7570 |
| cagr | -0.6284 |
| net_avg_win | 51.2367 |
| net_avg_loss | -71.0903 |
| avg_hold_time_bars | 24.1017 |
| exposure | 0.6853 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
