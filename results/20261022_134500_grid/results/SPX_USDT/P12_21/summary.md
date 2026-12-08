# EMA Hourly Continuation — SPX/USDT P12_21

**Symbol:** SPX/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 835 |
| net_profit_factor | 0.4637 |
| net_win_rate | 0.4144 |
| gross_profit_factor | 0.8646 |
| gross_win_rate | 0.4395 |
| sharpe_ratio | -11.4407 |
| sortino_ratio | -6.2923 |
| max_drawdown | 0.9880 |
| cagr | -0.9589 |
| net_avg_win | 24.6820 |
| net_avg_loss | -37.6648 |
| avg_hold_time_bars | 2.3808 |
| exposure | 0.1643 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
