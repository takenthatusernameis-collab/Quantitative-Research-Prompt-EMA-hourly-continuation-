# EMA Hourly Continuation — HSK/USDT P26_144

**Symbol:** HSK/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 264 |
| net_profit_factor | 0.3756 |
| net_win_rate | 0.3902 |
| gross_profit_factor | 0.6534 |
| gross_win_rate | 0.4053 |
| sharpe_ratio | -6.2961 |
| sortino_ratio | -1.9203 |
| max_drawdown | 0.7446 |
| cagr | -0.6225 |
| net_avg_win | 43.1841 |
| net_avg_loss | -73.5614 |
| avg_hold_time_bars | 20.0455 |
| exposure | 0.4375 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
