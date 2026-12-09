# EMA Hourly Continuation — TOKEN/USDT P12_34

**Symbol:** TOKEN/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 642 |
| net_profit_factor | 0.4402 |
| net_win_rate | 0.4424 |
| gross_profit_factor | 0.8336 |
| gross_win_rate | 0.4642 |
| sharpe_ratio | -8.8478 |
| sortino_ratio | -4.2709 |
| max_drawdown | 0.9476 |
| cagr | -0.8810 |
| net_avg_win | 26.1858 |
| net_avg_loss | -47.1924 |
| avg_hold_time_bars | 4.9517 |
| exposure | 0.2649 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
