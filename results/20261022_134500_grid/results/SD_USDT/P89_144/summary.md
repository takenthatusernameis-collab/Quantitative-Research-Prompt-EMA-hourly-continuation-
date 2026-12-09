# EMA Hourly Continuation — SD/USDT P89_144

**Symbol:** SD/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 282 |
| net_profit_factor | 0.3742 |
| net_win_rate | 0.3652 |
| gross_profit_factor | 0.6259 |
| gross_win_rate | 0.3759 |
| sharpe_ratio | -6.8927 |
| sortino_ratio | -2.2157 |
| max_drawdown | 0.7763 |
| cagr | -0.6532 |
| net_avg_win | 44.5965 |
| net_avg_loss | -68.5810 |
| avg_hold_time_bars | 8.0887 |
| exposure | 0.1886 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
