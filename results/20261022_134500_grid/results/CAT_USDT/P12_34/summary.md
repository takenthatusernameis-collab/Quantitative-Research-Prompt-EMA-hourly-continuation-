# EMA Hourly Continuation — CAT/USDT P12_34

**Symbol:** CAT/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 728 |
| net_profit_factor | 0.4372 |
| net_win_rate | 0.4176 |
| gross_profit_factor | 0.7988 |
| gross_win_rate | 0.4341 |
| sharpe_ratio | -9.9074 |
| sortino_ratio | -5.1193 |
| max_drawdown | 0.9681 |
| cagr | -0.9177 |
| net_avg_win | 24.7193 |
| net_avg_loss | -40.5374 |
| avg_hold_time_bars | 4.0110 |
| exposure | 0.2433 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
