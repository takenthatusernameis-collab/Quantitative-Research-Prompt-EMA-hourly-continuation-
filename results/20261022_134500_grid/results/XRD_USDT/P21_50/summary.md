# EMA Hourly Continuation — XRD/USDT P21_50

**Symbol:** XRD/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 507 |
| net_profit_factor | 0.3645 |
| net_win_rate | 0.3807 |
| gross_profit_factor | 0.6452 |
| gross_win_rate | 0.3866 |
| sharpe_ratio | -9.3515 |
| sortino_ratio | -4.0121 |
| max_drawdown | 0.9416 |
| cagr | -0.8663 |
| net_avg_win | 27.8299 |
| net_avg_loss | -46.9296 |
| avg_hold_time_bars | 6.7692 |
| exposure | 0.2860 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
