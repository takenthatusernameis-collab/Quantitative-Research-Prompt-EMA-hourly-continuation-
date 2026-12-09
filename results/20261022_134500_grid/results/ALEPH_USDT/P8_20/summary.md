# EMA Hourly Continuation — ALEPH/USDT P8_20

**Symbol:** ALEPH/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 675 |
| net_profit_factor | 0.2960 |
| net_win_rate | 0.4000 |
| gross_profit_factor | 0.6513 |
| gross_win_rate | 0.4296 |
| sharpe_ratio | -11.6529 |
| sortino_ratio | -5.7788 |
| max_drawdown | 0.9844 |
| cagr | -0.9511 |
| net_avg_win | 15.3203 |
| net_avg_loss | -34.5092 |
| avg_hold_time_bars | 4.1170 |
| exposure | 0.2316 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
