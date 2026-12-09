# EMA Hourly Continuation — TT/USDT P12_34

**Symbol:** TT/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1417 |
| net_profit_factor | 0.2478 |
| net_win_rate | 0.2872 |
| gross_profit_factor | 0.5375 |
| gross_win_rate | 0.3063 |
| sharpe_ratio | -15.9693 |
| sortino_ratio | -8.5836 |
| max_drawdown | 1.0000 |
| cagr | -0.9859 |
| net_avg_win | 8.0957 |
| net_avg_loss | -13.1631 |
| avg_hold_time_bars | 5.0071 |
| exposure | 0.3211 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
