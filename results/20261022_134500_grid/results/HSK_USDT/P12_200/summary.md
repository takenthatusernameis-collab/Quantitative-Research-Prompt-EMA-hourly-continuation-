# EMA Hourly Continuation — HSK/USDT P12_200

**Symbol:** HSK/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 245 |
| net_profit_factor | 0.4450 |
| net_win_rate | 0.4041 |
| gross_profit_factor | 0.6892 |
| gross_win_rate | 0.4204 |
| sharpe_ratio | -5.0510 |
| sortino_ratio | -1.4824 |
| max_drawdown | 0.6463 |
| cagr | -0.5189 |
| net_avg_win | 51.4962 |
| net_avg_loss | -78.4766 |
| avg_hold_time_bars | 33.0367 |
| exposure | 0.6691 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
