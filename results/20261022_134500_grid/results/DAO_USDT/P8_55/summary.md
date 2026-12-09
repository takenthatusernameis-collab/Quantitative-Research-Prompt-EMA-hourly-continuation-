# EMA Hourly Continuation — DAO/USDT P8_55

**Symbol:** DAO/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 828 |
| net_profit_factor | 0.2425 |
| net_win_rate | 0.3080 |
| gross_profit_factor | 0.4570 |
| gross_win_rate | 0.3249 |
| sharpe_ratio | -15.2038 |
| sortino_ratio | -8.4119 |
| max_drawdown | 0.9969 |
| cagr | -0.9848 |
| net_avg_win | 12.5123 |
| net_avg_loss | -22.9639 |
| avg_hold_time_bars | 7.1872 |
| exposure | 0.4959 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
