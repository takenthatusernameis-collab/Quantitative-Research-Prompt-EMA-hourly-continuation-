# EMA Hourly Continuation — HSK/USDT P8_200

**Symbol:** HSK/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 263 |
| net_profit_factor | 0.5067 |
| net_win_rate | 0.4411 |
| gross_profit_factor | 0.7976 |
| gross_win_rate | 0.4525 |
| sharpe_ratio | -4.4094 |
| sortino_ratio | -1.3451 |
| max_drawdown | 0.6092 |
| cagr | -0.4804 |
| net_avg_win | 52.6944 |
| net_avg_loss | -82.0656 |
| avg_hold_time_bars | 33.1331 |
| exposure | 0.7203 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
