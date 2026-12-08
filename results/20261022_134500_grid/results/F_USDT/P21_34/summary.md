# EMA Hourly Continuation — F/USDT P21_34

**Symbol:** F/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 652 |
| net_profit_factor | 0.4081 |
| net_win_rate | 0.4264 |
| gross_profit_factor | 0.9040 |
| gross_win_rate | 0.4586 |
| sharpe_ratio | -10.9322 |
| sortino_ratio | -5.3577 |
| max_drawdown | 0.9780 |
| cagr | -0.9353 |
| net_avg_win | 24.2153 |
| net_avg_loss | -44.1084 |
| avg_hold_time_bars | 3.1580 |
| exposure | 0.1716 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
