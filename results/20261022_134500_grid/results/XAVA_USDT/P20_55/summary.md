# EMA Hourly Continuation — XAVA/USDT P20_55

**Symbol:** XAVA/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 393 |
| net_profit_factor | 0.2090 |
| net_win_rate | 0.3588 |
| gross_profit_factor | 0.6707 |
| gross_win_rate | 0.4046 |
| sharpe_ratio | -10.4770 |
| sortino_ratio | -4.0321 |
| max_drawdown | 0.9499 |
| cagr | -0.8863 |
| net_avg_win | 17.7858 |
| net_avg_loss | -47.6147 |
| avg_hold_time_bars | 9.8117 |
| exposure | 0.3213 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
