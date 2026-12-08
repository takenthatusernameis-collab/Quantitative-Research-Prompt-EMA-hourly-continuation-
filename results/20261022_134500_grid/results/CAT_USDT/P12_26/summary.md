# EMA Hourly Continuation — CAT/USDT P12_26

**Symbol:** CAT/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 773 |
| net_profit_factor | 0.3892 |
| net_win_rate | 0.4075 |
| gross_profit_factor | 0.7825 |
| gross_win_rate | 0.4230 |
| sharpe_ratio | -11.5713 |
| sortino_ratio | -6.1934 |
| max_drawdown | 0.9853 |
| cagr | -0.9537 |
| net_avg_win | 19.9247 |
| net_avg_loss | -35.2133 |
| avg_hold_time_bars | 3.0543 |
| exposure | 0.1968 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
