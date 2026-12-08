# EMA Hourly Continuation — GOAT/USDT P8_50

**Symbol:** GOAT/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 618 |
| net_profit_factor | 0.4569 |
| net_win_rate | 0.4353 |
| gross_profit_factor | 0.7487 |
| gross_win_rate | 0.4466 |
| sharpe_ratio | -7.6170 |
| sortino_ratio | -3.5789 |
| max_drawdown | 0.9173 |
| cagr | -0.8265 |
| net_avg_win | 28.4878 |
| net_avg_loss | -48.0613 |
| avg_hold_time_bars | 9.3285 |
| exposure | 0.4765 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
