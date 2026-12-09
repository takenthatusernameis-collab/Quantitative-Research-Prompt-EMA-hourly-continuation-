# EMA Hourly Continuation — SPA/USDT P8_89

**Symbol:** SPA/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 414 |
| net_profit_factor | 0.4801 |
| net_win_rate | 0.4324 |
| gross_profit_factor | 0.7771 |
| gross_win_rate | 0.4372 |
| sharpe_ratio | -6.0382 |
| sortino_ratio | -2.3467 |
| max_drawdown | 0.7890 |
| cagr | -0.6729 |
| net_avg_win | 40.4267 |
| net_avg_loss | -64.1381 |
| avg_hold_time_bars | 16.4928 |
| exposure | 0.5690 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
