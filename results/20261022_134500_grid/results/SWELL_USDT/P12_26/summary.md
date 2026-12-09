# EMA Hourly Continuation — SWELL/USDT P12_26

**Symbol:** SWELL/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 724 |
| net_profit_factor | 0.3932 |
| net_win_rate | 0.3771 |
| gross_profit_factor | 0.7816 |
| gross_win_rate | 0.3909 |
| sharpe_ratio | -11.8353 |
| sortino_ratio | -6.0969 |
| max_drawdown | 0.9839 |
| cagr | -0.9502 |
| net_avg_win | 23.3448 |
| net_avg_loss | -35.9395 |
| avg_hold_time_bars | 3.9033 |
| exposure | 0.2355 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
