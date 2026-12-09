# EMA Hourly Continuation — WILD/USDT P21_200

**Symbol:** WILD/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 55 |
| net_profit_factor | 0.9420 |
| net_win_rate | 0.5455 |
| gross_profit_factor | 1.1753 |
| gross_win_rate | 0.5455 |
| sharpe_ratio | -0.1535 |
| sortino_ratio | -0.0221 |
| max_drawdown | 0.0605 |
| cagr | -0.0117 |
| net_avg_win | 86.6105 |
| net_avg_loss | -110.3359 |
| avg_hold_time_bars | 194.8182 |
| exposure | 0.8929 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
