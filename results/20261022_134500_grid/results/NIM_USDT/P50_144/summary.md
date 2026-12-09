# EMA Hourly Continuation — NIM/USDT P50_144

**Symbol:** NIM/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 207 |
| net_profit_factor | 0.3596 |
| net_win_rate | 0.3430 |
| gross_profit_factor | 0.5622 |
| gross_win_rate | 0.3527 |
| sharpe_ratio | -6.0476 |
| sortino_ratio | -1.6507 |
| max_drawdown | 0.6815 |
| cagr | -0.5551 |
| net_avg_win | 53.2530 |
| net_avg_loss | -77.3039 |
| avg_hold_time_bars | 18.1691 |
| exposure | 0.3109 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
