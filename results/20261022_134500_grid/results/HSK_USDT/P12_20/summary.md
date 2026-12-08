# EMA Hourly Continuation — HSK/USDT P12_20

**Symbol:** HSK/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 609 |
| net_profit_factor | 0.2493 |
| net_win_rate | 0.3268 |
| gross_profit_factor | 0.7825 |
| gross_win_rate | 0.4105 |
| sharpe_ratio | -15.5233 |
| sortino_ratio | -7.6660 |
| max_drawdown | 0.9970 |
| cagr | -0.9851 |
| net_avg_win | 16.6400 |
| net_avg_loss | -32.3935 |
| avg_hold_time_bars | 4.6749 |
| exposure | 0.2353 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
