# EMA Hourly Continuation — CVC/USDT P50_144

**Symbol:** CVC/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 234 |
| net_profit_factor | 0.6822 |
| net_win_rate | 0.5171 |
| gross_profit_factor | 1.0915 |
| gross_win_rate | 0.5256 |
| sharpe_ratio | -2.4468 |
| sortino_ratio | -0.7199 |
| max_drawdown | 0.3992 |
| cagr | -0.2897 |
| net_avg_win | 66.3574 |
| net_avg_loss | -104.1615 |
| avg_hold_time_bars | 14.5000 |
| exposure | 0.2828 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
