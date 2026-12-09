# EMA Hourly Continuation — DAO/USDT P12_21

**Symbol:** DAO/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1089 |
| net_profit_factor | 0.1440 |
| net_win_rate | 0.2479 |
| gross_profit_factor | 0.3837 |
| gross_win_rate | 0.2828 |
| sharpe_ratio | -23.0216 |
| sortino_ratio | -15.0603 |
| max_drawdown | 1.0000 |
| cagr | -0.9996 |
| net_avg_win | 6.2307 |
| net_avg_loss | -14.2638 |
| avg_hold_time_bars | 2.6621 |
| exposure | 0.2416 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
