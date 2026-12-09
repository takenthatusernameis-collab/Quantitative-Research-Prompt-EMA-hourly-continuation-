# EMA Hourly Continuation — NIM/USDT P12_34

**Symbol:** NIM/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 627 |
| net_profit_factor | 0.3297 |
| net_win_rate | 0.3748 |
| gross_profit_factor | 0.6531 |
| gross_win_rate | 0.3892 |
| sharpe_ratio | -11.6533 |
| sortino_ratio | -5.5829 |
| max_drawdown | 0.9813 |
| cagr | -0.9416 |
| net_avg_win | 20.5182 |
| net_avg_loss | -37.3064 |
| avg_hold_time_bars | 7.0941 |
| exposure | 0.3676 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
