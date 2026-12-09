# EMA Hourly Continuation — BRISE/USDT P21_144

**Symbol:** BRISE/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 451 |
| net_profit_factor | 0.3978 |
| net_win_rate | 0.3459 |
| gross_profit_factor | 0.5768 |
| gross_win_rate | 0.3459 |
| sharpe_ratio | -8.5601 |
| sortino_ratio | -3.4863 |
| max_drawdown | 0.8978 |
| cagr | -0.8050 |
| net_avg_win | 37.8280 |
| net_avg_loss | -50.2917 |
| avg_hold_time_bars | 12.7672 |
| exposure | 0.4798 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
