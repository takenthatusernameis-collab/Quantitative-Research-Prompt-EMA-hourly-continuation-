# EMA Hourly Continuation — HFT/USDT P8_21

**Symbol:** HFT/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 729 |
| net_profit_factor | 0.3264 |
| net_win_rate | 0.3896 |
| gross_profit_factor | 0.6048 |
| gross_win_rate | 0.4019 |
| sharpe_ratio | -11.4238 |
| sortino_ratio | -5.8730 |
| max_drawdown | 0.9829 |
| cagr | -0.9464 |
| net_avg_win | 16.7643 |
| net_avg_loss | -32.7757 |
| avg_hold_time_bars | 6.0206 |
| exposure | 0.3628 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
