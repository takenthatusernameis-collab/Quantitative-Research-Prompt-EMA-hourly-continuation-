# EMA Hourly Continuation — DAO/USDT P34_100

**Symbol:** DAO/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 535 |
| net_profit_factor | 0.2144 |
| net_win_rate | 0.2879 |
| gross_profit_factor | 0.3945 |
| gross_win_rate | 0.3028 |
| sharpe_ratio | -12.9696 |
| sortino_ratio | -5.8077 |
| max_drawdown | 0.9817 |
| cagr | -0.9447 |
| net_avg_win | 17.3899 |
| net_avg_loss | -32.7775 |
| avg_hold_time_bars | 6.8972 |
| exposure | 0.3075 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
