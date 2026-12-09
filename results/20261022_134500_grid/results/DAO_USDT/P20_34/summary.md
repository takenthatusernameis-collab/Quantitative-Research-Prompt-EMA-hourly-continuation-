# EMA Hourly Continuation — DAO/USDT P20_34

**Symbol:** DAO/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 869 |
| net_profit_factor | 0.1646 |
| net_win_rate | 0.2417 |
| gross_profit_factor | 0.3853 |
| gross_win_rate | 0.2727 |
| sharpe_ratio | -20.3567 |
| sortino_ratio | -11.9179 |
| max_drawdown | 0.9998 |
| cagr | -0.9979 |
| net_avg_win | 9.3778 |
| net_avg_loss | -18.1595 |
| avg_hold_time_bars | 3.1703 |
| exposure | 0.2296 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
