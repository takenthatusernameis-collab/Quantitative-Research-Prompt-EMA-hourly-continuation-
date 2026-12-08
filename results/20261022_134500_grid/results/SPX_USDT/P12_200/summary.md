# EMA Hourly Continuation — SPX/USDT P12_200

**Symbol:** SPX/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 177 |
| net_profit_factor | 0.6865 |
| net_win_rate | 0.4746 |
| gross_profit_factor | 0.8896 |
| gross_win_rate | 0.4746 |
| sharpe_ratio | -2.0588 |
| sortino_ratio | -0.5205 |
| max_drawdown | 0.3324 |
| cagr | -0.2195 |
| net_avg_win | 75.5565 |
| net_avg_loss | -99.4057 |
| avg_hold_time_bars | 53.5537 |
| exposure | 0.7835 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
