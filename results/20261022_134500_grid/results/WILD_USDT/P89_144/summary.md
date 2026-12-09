# EMA Hourly Continuation — WILD/USDT P89_144

**Symbol:** WILD/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 277 |
| net_profit_factor | 0.7468 |
| net_win_rate | 0.5054 |
| gross_profit_factor | 1.0616 |
| gross_win_rate | 0.5090 |
| sharpe_ratio | -2.1844 |
| sortino_ratio | -0.6981 |
| max_drawdown | 0.4367 |
| cagr | -0.2798 |
| net_avg_win | 76.2714 |
| net_avg_loss | -104.3732 |
| avg_hold_time_bars | 6.8014 |
| exposure | 0.1570 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
