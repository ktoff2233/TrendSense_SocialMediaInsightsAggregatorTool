import '../styles/TrendingCard.css';
import '../styles/Modal.css';
import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

function BarChartPopup({ trend_name, data, xLabel, yLabel, xData, yData }) {
    const isDataEmpty = !data || data.length === 0;
    const CustomizedTick = ({ x, y, payload }) => {
        const displayValue = payload.value.length > 15 ? payload.value.slice(0, 15) + '…' : payload.value;
        return (
            <text
                x={x}
                y={y}
                dy={10}
                textAnchor="end"
                className="chart-x-tick-text"
            >
                {displayValue}
            </text>
        );
    };
    return (
        <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', padding: '15px' }}>
            <div style={{ width: '90vw', height: '75vh', maxWidth: '1800px', maxHeight: '800px', margin: 'auto' }}>
                <h3 style={{ marginBottom: '1rem', textAlign: 'center', color: '#333' }}>{trend_name}</h3>

                {isDataEmpty ? (
                    <div style={{ textAlign: 'center', color: '#999', fontSize: '18px', marginTop: '40px' }}>
                        No data available to display.
                    </div>
                ) : (
                <ResponsiveContainer width="100%" height="90%">
                    <BarChart data={data} margin={{ top: 15, right: 30, left: 40, bottom: 40 }}>
                        <defs>
                            <linearGradient id="colorUv" x1="0" y1="0" x2="0" y2="1">
                                <stop offset="5%" stopColor="#8884d8" stopOpacity={0.8} />
                                <stop offset="95%" stopColor="#82ca9d" stopOpacity={0.8} />
                            </linearGradient>
                        </defs>
                        <CartesianGrid strokeDasharray="3 3" stroke="#ccc" />
                        <XAxis
                            dataKey={xData}
                            label={{ value: xLabel, position: 'bottom', fill: '#555', fontSize: 14 }}
                            tick={{ fill: '#555', fontSize: 12 }}
                            interval={0}
                            tickFormatter={(value) => value.length > 10 ? value.slice(0, 10) + '…' : value}
                        />
                        <YAxis
                            label={{ value: yLabel, angle: -90, position: 'insideLeft', fill: '#555', fontSize: 14 }}
                            tick={{ fill: '#555', fontSize: 12 }}
                        />
                        <Tooltip
                            formatter={(value) => new Intl.NumberFormat().format(value)}
                            contentStyle={{ backgroundColor: '#f5f5f5', border: '1px solid #ccc', borderRadius: '5px' }}
                            itemStyle={{ color: '#555' }}
                            labelStyle={{ fontWeight: 'bold', color: '#333' }}

                        />
                        <Bar dataKey={yData} fill="url(#colorUv)" />
                    </BarChart>
                </ResponsiveContainer>)}
            </div>
        </div>
    );
}

export default BarChartPopup;