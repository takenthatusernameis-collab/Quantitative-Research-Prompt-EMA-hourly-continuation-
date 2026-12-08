# EMA Hourly Continuation — SUPRA/USDT P20_55

**Symbol:** SUPRA/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 668 |
| net_profit_factor | 0.5324 |
| net_win_rate | 0.4042 |
| gross_profit_factor | 0.8010 |
| gross_win_rate | 0.4072 |
| sharpe_ratio | -8.6313 |
| sortino_ratio | -4.2131 |
| max_drawdown | 0.9456 |
| cagr | -0.8740 |
| net_avg_win | 39.6951 |
| net_avg_loss | -50.5831 |
| avg_hold_time_bars | 3.7814 |
| exposure | 0.2105 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
