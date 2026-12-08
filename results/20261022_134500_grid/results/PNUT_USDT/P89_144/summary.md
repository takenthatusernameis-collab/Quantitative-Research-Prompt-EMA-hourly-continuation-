# EMA Hourly Continuation — PNUT/USDT P89_144

**Symbol:** PNUT/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 321 |
| net_profit_factor | 0.4618 |
| net_win_rate | 0.4206 |
| gross_profit_factor | 0.8021 |
| gross_win_rate | 0.4330 |
| sharpe_ratio | -6.0609 |
| sortino_ratio | -2.0770 |
| max_drawdown | 0.7681 |
| cagr | -0.6337 |
| net_avg_win | 47.6806 |
| net_avg_loss | -74.9393 |
| avg_hold_time_bars | 5.5296 |
| exposure | 0.1467 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
