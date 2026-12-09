# EMA Hourly Continuation — ZEUS/USDT P34_144

**Symbol:** ZEUS/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 446 |
| net_profit_factor | 0.4892 |
| net_win_rate | 0.3565 |
| gross_profit_factor | 0.6541 |
| gross_win_rate | 0.3610 |
| sharpe_ratio | -7.8795 |
| sortino_ratio | -3.1524 |
| max_drawdown | 0.8837 |
| cagr | -0.7818 |
| net_avg_win | 52.7411 |
| net_avg_loss | -59.7312 |
| avg_hold_time_bars | 10.5919 |
| exposure | 0.3937 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
