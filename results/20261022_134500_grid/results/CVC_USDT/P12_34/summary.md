# EMA Hourly Continuation — CVC/USDT P12_34

**Symbol:** CVC/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 467 |
| net_profit_factor | 0.4814 |
| net_win_rate | 0.4775 |
| gross_profit_factor | 1.0060 |
| gross_win_rate | 0.5032 |
| sharpe_ratio | -6.2428 |
| sortino_ratio | -2.5778 |
| max_drawdown | 0.8263 |
| cagr | -0.7155 |
| net_avg_win | 34.1802 |
| net_avg_loss | -64.8948 |
| avg_hold_time_bars | 7.0857 |
| exposure | 0.2757 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
