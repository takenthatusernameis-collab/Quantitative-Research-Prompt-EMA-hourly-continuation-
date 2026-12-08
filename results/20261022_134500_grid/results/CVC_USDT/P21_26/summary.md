# EMA Hourly Continuation — CVC/USDT P21_26

**Symbol:** CVC/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 457 |
| net_profit_factor | 0.2657 |
| net_win_rate | 0.3829 |
| gross_profit_factor | 0.9021 |
| gross_win_rate | 0.4464 |
| sharpe_ratio | -11.0000 |
| sortino_ratio | -4.6252 |
| max_drawdown | 0.9633 |
| cagr | -0.9096 |
| net_avg_win | 19.9057 |
| net_avg_loss | -46.4955 |
| avg_hold_time_bars | 4.6280 |
| exposure | 0.1762 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
