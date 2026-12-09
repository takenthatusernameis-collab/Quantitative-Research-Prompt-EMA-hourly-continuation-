# EMA Hourly Continuation — ZEUS/USDT P20_26

**Symbol:** ZEUS/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 867 |
| net_profit_factor | 0.3360 |
| net_win_rate | 0.3333 |
| gross_profit_factor | 0.7684 |
| gross_win_rate | 0.3541 |
| sharpe_ratio | -16.2346 |
| sortino_ratio | -9.2517 |
| max_drawdown | 0.9986 |
| cagr | -0.9915 |
| net_avg_win | 17.4837 |
| net_avg_loss | -26.0177 |
| avg_hold_time_bars | 1.8558 |
| exposure | 0.1341 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
