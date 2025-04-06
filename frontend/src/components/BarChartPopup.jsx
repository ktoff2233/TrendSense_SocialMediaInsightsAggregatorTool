import '../styles/TrendingCard.css';
import '../styles/Modal.css';
import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

function BarChartPopup({ trend_name, data, xLabel, yLabel, xData, yData }) {
    return (
        <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', padding: '20px' }}>
            <div style={{ width: '60vw', height: '70vh', maxWidth: '1200px', maxHeight: '800px', margin: 'auto' }}>
                <h3 style={{ marginBottom: '1rem', textAlign: 'center' }}>{trend_name}</h3>

                <ResponsiveContainer width="100%" height="90%">
                    <BarChart data={data}>
                        <CartesianGrid strokeDasharray="3 3" />
                        <XAxis dataKey={xData} label={{ value: xLabel, position: 'bottom' }} />
                        <YAxis label={{ value: yLabel, angle: -90, position: 'insideLeft' }} />
                        <Tooltip />
                        <Bar dataKey={yData} fill="#8884d8" />
                    </BarChart>
                </ResponsiveContainer>
            </div>
        </div>
    );
}
export default BarChartPopup;
