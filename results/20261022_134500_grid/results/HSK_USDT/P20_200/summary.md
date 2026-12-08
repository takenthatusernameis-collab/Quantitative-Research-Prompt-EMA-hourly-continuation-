# EMA Hourly Continuation — HSK/USDT P20_200

**Symbol:** HSK/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 238 |
| net_profit_factor | 0.4164 |
| net_win_rate | 0.3950 |
| gross_profit_factor | 0.6508 |
| gross_win_rate | 0.4076 |
| sharpe_ratio | -5.2790 |
| sortino_ratio | -1.5224 |
| max_drawdown | 0.6606 |
| cagr | -0.5331 |
| net_avg_win | 49.3782 |
| net_avg_loss | -77.4169 |
| avg_hold_time_bars | 30.2059 |
| exposure | 0.5943 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
