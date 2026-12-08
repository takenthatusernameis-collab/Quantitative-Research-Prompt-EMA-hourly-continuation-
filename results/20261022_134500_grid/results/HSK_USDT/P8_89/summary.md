# EMA Hourly Continuation — HSK/USDT P8_89

**Symbol:** HSK/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 389 |
| net_profit_factor | 0.4742 |
| net_win_rate | 0.4447 |
| gross_profit_factor | 0.8207 |
| gross_win_rate | 0.4679 |
| sharpe_ratio | -5.9226 |
| sortino_ratio | -2.1945 |
| max_drawdown | 0.7871 |
| cagr | -0.6669 |
| net_avg_win | 40.7059 |
| net_avg_loss | -68.7535 |
| avg_hold_time_bars | 18.4653 |
| exposure | 0.5938 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
