# EMA Hourly Continuation — XRD/USDT P34_55

**Symbol:** XRD/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 423 |
| net_profit_factor | 0.2801 |
| net_win_rate | 0.3381 |
| gross_profit_factor | 0.5592 |
| gross_win_rate | 0.3546 |
| sharpe_ratio | -10.0379 |
| sortino_ratio | -3.9652 |
| max_drawdown | 0.9393 |
| cagr | -0.8668 |
| net_avg_win | 25.4876 |
| net_avg_loss | -46.4737 |
| avg_hold_time_bars | 5.2128 |
| exposure | 0.1837 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
