# EMA Hourly Continuation — CCD/USDT P20_200

**Symbol:** CCD/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 346 |
| net_profit_factor | 0.5733 |
| net_win_rate | 0.4451 |
| gross_profit_factor | 0.8514 |
| gross_win_rate | 0.4566 |
| sharpe_ratio | -2.9618 |
| sortino_ratio | -0.7675 |
| max_drawdown | 0.6190 |
| cagr | -0.3090 |
| net_avg_win | 52.8942 |
| net_avg_loss | -74.0082 |
| avg_hold_time_bars | 39.6763 |
| exposure | 0.6212 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
