# EMA Hourly Continuation — NIM/USDT P34_144

**Symbol:** NIM/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 225 |
| net_profit_factor | 0.4223 |
| net_win_rate | 0.3778 |
| gross_profit_factor | 0.6137 |
| gross_win_rate | 0.3778 |
| sharpe_ratio | -5.3835 |
| sortino_ratio | -1.5214 |
| max_drawdown | 0.6461 |
| cagr | -0.5248 |
| net_avg_win | 55.2224 |
| net_avg_loss | -79.3949 |
| avg_hold_time_bars | 24.8800 |
| exposure | 0.4627 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
