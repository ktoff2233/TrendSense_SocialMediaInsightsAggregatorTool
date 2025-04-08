import React, { useEffect, useRef } from 'react';
import * as d3 from 'd3';

const BubbleChart = ({data, chartTitle}) => {
  const svgRef = useRef();
  const tooltipRef = useRef();

  useEffect(() => {
    if(!data || data.length === 0) return; // Check if data is available

  }, [data]);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
    <h2 style={{ textAlign: 'center' }}>{chartTitle} Bubble Chart</h2>
    <svg ref={svgRef} width={600} height={600} />
    <div ref={tooltipRef}></div>
  </div>
  );
};

export default BubbleChart;
