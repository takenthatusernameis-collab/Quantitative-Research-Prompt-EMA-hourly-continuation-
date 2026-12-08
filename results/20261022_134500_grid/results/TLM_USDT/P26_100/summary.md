# EMA Hourly Continuation — TLM/USDT P26_100

**Symbol:** TLM/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 416 |
| net_profit_factor | 0.4652 |
| net_win_rate | 0.4087 |
| gross_profit_factor | 0.7546 |
| gross_win_rate | 0.4303 |
| sharpe_ratio | -6.5875 |
| sortino_ratio | -2.5567 |
| max_drawdown | 0.8180 |
| cagr | -0.7055 |
| net_avg_win | 41.7091 |
| net_avg_loss | -61.9618 |
| avg_hold_time_bars | 9.5048 |
| exposure | 0.3268 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
