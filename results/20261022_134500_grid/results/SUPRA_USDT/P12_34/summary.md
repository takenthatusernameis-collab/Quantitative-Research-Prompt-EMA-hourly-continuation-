# EMA Hourly Continuation — SUPRA/USDT P12_34

**Symbol:** SUPRA/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 853 |
| net_profit_factor | 0.5857 |
| net_win_rate | 0.4174 |
| gross_profit_factor | 0.9139 |
| gross_win_rate | 0.4197 |
| sharpe_ratio | -9.7314 |
| sortino_ratio | -5.4222 |
| max_drawdown | 0.9760 |
| cagr | -0.9279 |
| net_avg_win | 38.6238 |
| net_avg_loss | -47.2383 |
| avg_hold_time_bars | 3.2849 |
| exposure | 0.2335 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
