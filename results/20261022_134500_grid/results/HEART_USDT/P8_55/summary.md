# EMA Hourly Continuation — HEART/USDT P8_55

**Symbol:** HEART/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 808 |
| net_profit_factor | 0.4683 |
| net_win_rate | 0.4208 |
| gross_profit_factor | 0.6775 |
| gross_win_rate | 0.4233 |
| sharpe_ratio | -6.3205 |
| sortino_ratio | -2.5054 |
| max_drawdown | 0.9586 |
| cagr | -0.7109 |
| net_avg_win | 24.7566 |
| net_avg_loss | -38.4060 |
| avg_hold_time_bars | 13.6646 |
| exposure | 0.5019 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
