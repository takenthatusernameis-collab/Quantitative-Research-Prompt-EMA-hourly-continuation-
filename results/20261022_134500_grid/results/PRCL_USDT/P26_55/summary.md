# EMA Hourly Continuation — PRCL/USDT P26_55

**Symbol:** PRCL/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 550 |
| net_profit_factor | 0.4893 |
| net_win_rate | 0.4218 |
| gross_profit_factor | 0.8297 |
| gross_win_rate | 0.4400 |
| sharpe_ratio | -8.0067 |
| sortino_ratio | -3.5615 |
| max_drawdown | 0.9100 |
| cagr | -0.8238 |
| net_avg_win | 37.5377 |
| net_avg_loss | -55.9736 |
| avg_hold_time_bars | 4.0618 |
| exposure | 0.1846 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
