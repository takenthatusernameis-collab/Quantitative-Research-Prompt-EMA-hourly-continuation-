# EMA Hourly Continuation — MORPHO/USDT P89_144

**Symbol:** MORPHO/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 294 |
| net_profit_factor | 0.4991 |
| net_win_rate | 0.4830 |
| gross_profit_factor | 0.8826 |
| gross_win_rate | 0.4864 |
| sharpe_ratio | -4.5736 |
| sortino_ratio | -1.5049 |
| max_drawdown | 0.6349 |
| cagr | -0.5177 |
| net_avg_win | 44.3274 |
| net_avg_loss | -82.9706 |
| avg_hold_time_bars | 5.2143 |
| exposure | 0.1278 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
