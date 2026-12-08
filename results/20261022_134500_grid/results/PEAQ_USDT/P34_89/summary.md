# EMA Hourly Continuation — PEAQ/USDT P34_89

**Symbol:** PEAQ/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 356 |
| net_profit_factor | 0.5719 |
| net_win_rate | 0.4775 |
| gross_profit_factor | 0.8649 |
| gross_win_rate | 0.4860 |
| sharpe_ratio | -3.7515 |
| sortino_ratio | -1.3387 |
| max_drawdown | 0.6327 |
| cagr | -0.4772 |
| net_avg_win | 46.2585 |
| net_avg_loss | -73.9273 |
| avg_hold_time_bars | 8.0646 |
| exposure | 0.2392 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
