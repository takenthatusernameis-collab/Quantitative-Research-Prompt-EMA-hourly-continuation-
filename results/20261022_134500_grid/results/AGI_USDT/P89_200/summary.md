# EMA Hourly Continuation — AGI/USDT P89_200

**Symbol:** AGI/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 194 |
| net_profit_factor | 0.6226 |
| net_win_rate | 0.4742 |
| gross_profit_factor | 0.8999 |
| gross_win_rate | 0.4742 |
| sharpe_ratio | -2.6161 |
| sortino_ratio | -0.6985 |
| max_drawdown | 0.3709 |
| cagr | -0.2791 |
| net_avg_win | 64.7768 |
| net_avg_loss | -93.8485 |
| avg_hold_time_bars | 16.9175 |
| exposure | 0.2735 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
