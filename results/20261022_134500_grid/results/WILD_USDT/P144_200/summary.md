# EMA Hourly Continuation — WILD/USDT P144_200

**Symbol:** WILD/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 201 |
| net_profit_factor | 0.6830 |
| net_win_rate | 0.4826 |
| gross_profit_factor | 0.9394 |
| gross_win_rate | 0.4826 |
| sharpe_ratio | -2.2698 |
| sortino_ratio | -0.6185 |
| max_drawdown | 0.3618 |
| cagr | -0.2507 |
| net_avg_win | 72.5355 |
| net_avg_loss | -99.0491 |
| avg_hold_time_bars | 9.0597 |
| exposure | 0.1517 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
