# EMA Hourly Continuation — CVC/USDT P89_144

**Symbol:** CVC/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 237 |
| net_profit_factor | 0.5058 |
| net_win_rate | 0.4852 |
| gross_profit_factor | 0.9598 |
| gross_win_rate | 0.4895 |
| sharpe_ratio | -4.2312 |
| sortino_ratio | -1.2467 |
| max_drawdown | 0.5806 |
| cagr | -0.4554 |
| net_avg_win | 50.2792 |
| net_avg_loss | -93.7065 |
| avg_hold_time_bars | 8.2954 |
| exposure | 0.1638 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
