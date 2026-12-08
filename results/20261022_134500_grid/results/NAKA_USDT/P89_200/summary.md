# EMA Hourly Continuation — NAKA/USDT P89_200

**Symbol:** NAKA/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 173 |
| net_profit_factor | 0.6191 |
| net_win_rate | 0.4798 |
| gross_profit_factor | 0.9621 |
| gross_win_rate | 0.4855 |
| sharpe_ratio | -2.7263 |
| sortino_ratio | -0.6846 |
| max_drawdown | 0.3798 |
| cagr | -0.2755 |
| net_avg_win | 69.9101 |
| net_avg_loss | -104.1318 |
| avg_hold_time_bars | 14.9653 |
| exposure | 0.2157 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
