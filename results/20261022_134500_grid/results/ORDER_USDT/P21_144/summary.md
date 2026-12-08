# EMA Hourly Continuation — ORDER/USDT P21_144

**Symbol:** ORDER/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 262 |
| net_profit_factor | 0.6213 |
| net_win_rate | 0.4695 |
| gross_profit_factor | 0.8933 |
| gross_win_rate | 0.4733 |
| sharpe_ratio | -3.2300 |
| sortino_ratio | -0.9917 |
| max_drawdown | 0.4898 |
| cagr | -0.3792 |
| net_avg_win | 63.9692 |
| net_avg_loss | -91.1018 |
| avg_hold_time_bars | 24.9962 |
| exposure | 0.5457 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
