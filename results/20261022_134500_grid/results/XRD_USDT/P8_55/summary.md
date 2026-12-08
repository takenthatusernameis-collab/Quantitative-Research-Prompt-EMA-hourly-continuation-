# EMA Hourly Continuation — XRD/USDT P8_55

**Symbol:** XRD/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 552 |
| net_profit_factor | 0.4046 |
| net_win_rate | 0.4022 |
| gross_profit_factor | 0.6857 |
| gross_win_rate | 0.4130 |
| sharpe_ratio | -8.1686 |
| sortino_ratio | -3.6100 |
| max_drawdown | 0.9219 |
| cagr | -0.8366 |
| net_avg_win | 28.0481 |
| net_avg_loss | -46.6370 |
| avg_hold_time_bars | 11.1304 |
| exposure | 0.5120 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
