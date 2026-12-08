# EMA Hourly Continuation — FORT/USDT P12_21

**Symbol:** FORT/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 622 |
| net_profit_factor | 0.2612 |
| net_win_rate | 0.3666 |
| gross_profit_factor | 0.6648 |
| gross_win_rate | 0.3987 |
| sharpe_ratio | -11.6239 |
| sortino_ratio | -5.5722 |
| max_drawdown | 0.9780 |
| cagr | -0.9366 |
| net_avg_win | 15.1616 |
| net_avg_loss | -33.5912 |
| avg_hold_time_bars | 4.3039 |
| exposure | 0.2213 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
