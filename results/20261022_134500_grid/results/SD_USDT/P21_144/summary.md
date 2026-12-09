# EMA Hourly Continuation — SD/USDT P21_144

**Symbol:** SD/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 311 |
| net_profit_factor | 0.5226 |
| net_win_rate | 0.4212 |
| gross_profit_factor | 0.7562 |
| gross_win_rate | 0.4309 |
| sharpe_ratio | -4.6764 |
| sortino_ratio | -1.5587 |
| max_drawdown | 0.6611 |
| cagr | -0.5228 |
| net_avg_win | 53.4752 |
| net_avg_loss | -74.4712 |
| avg_hold_time_bars | 18.0000 |
| exposure | 0.4628 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
