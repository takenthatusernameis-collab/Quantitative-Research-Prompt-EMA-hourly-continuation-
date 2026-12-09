# EMA Hourly Continuation — KRL/USDT P21_50

**Symbol:** KRL/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 278 |
| net_profit_factor | 0.1653 |
| net_win_rate | 0.2950 |
| gross_profit_factor | 0.7415 |
| gross_win_rate | 0.4101 |
| sharpe_ratio | -11.4981 |
| sortino_ratio | -3.9916 |
| max_drawdown | 0.9535 |
| cagr | -0.8936 |
| net_avg_win | 23.0305 |
| net_avg_loss | -58.2851 |
| avg_hold_time_bars | 10.9281 |
| exposure | 0.2532 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
