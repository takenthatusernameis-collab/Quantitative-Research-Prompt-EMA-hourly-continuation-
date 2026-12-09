# EMA Hourly Continuation — WILD/USDT P8_21

**Symbol:** WILD/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 849 |
| net_profit_factor | 0.4619 |
| net_win_rate | 0.3910 |
| gross_profit_factor | 0.8431 |
| gross_win_rate | 0.4028 |
| sharpe_ratio | -11.3267 |
| sortino_ratio | -6.2715 |
| max_drawdown | 0.9862 |
| cagr | -0.9544 |
| net_avg_win | 25.4843 |
| net_avg_loss | -35.4263 |
| avg_hold_time_bars | 3.6031 |
| exposure | 0.2549 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
