import React, { useEffect, useRef } from 'react';
import * as d3 from 'd3';

const BubbleChart = ({data, chartTitle}) => {
  const svgRef = useRef();
  const tooltipRef = useRef();
    

  useEffect(() => {
    if(!data || data.length === 0) return; // Check if data is available

    const categoryCounts = {};
    data.forEach((category) => {
      categoryCounts[category] = (categoryCounts[category] || 0) + 1;
    });

    const bubbles = Object.entries(categoryCounts).map(([name, value]) => ({
      name,
      value,
    }));

    // 2. Set up SVG
    const width = svgRef.current.clientWidth || 600;
    const height = svgRef.current.clientHeight || 600;

    
    const svg = d3.select(svgRef.current);
    svg.selectAll('*').remove(); // clear on rerender

    // Scale Radius of Bubbles
    const radiusScale = d3.scaleSqrt()
      .domain([0, d3.max(bubbles, d => d.value)])
      .range([5, Math.min(width, height) / 10]); // Adjust based on screen size
    

    // 4. Force simulation with slight floating movement
    const simulation = d3.forceSimulation(bubbles)
      .force('charge', d3.forceManyBody().strength(5))
      .force('center', d3.forceCenter(width / 2, height / 2))
      .force('collision', d3.forceCollide(d => radiusScale(d.value) + 2))
      .force('x', d3.forceX().strength(0.05))  // Small force on X axis for slight horizontal movement
      .force('y', d3.forceY().strength(0.05))  // Small force on Y axis for slight vertical movement
      .on('tick', ticked);

    const node = svg
      .selectAll('circle')
      .data(bubbles)
      .enter()
      .append('circle')
      .attr('r', d => radiusScale(d.value))
      .attr('fill', (d, i) => d3.rgb(d3.schemeCategory10[i % 10]).darker(0.5)) // Darker color
      .attr('stroke', '#333')
      .attr('stroke-width', 1.5)
      .style('opacity', 0.8);

    const watercolorColors = [
      "#FF99C8", "#FCF6BD", "#D0F4DE", "#A9DEF9", "#E4C1F9"
    ];
    // Apply coloiurs
    node.attr('fill', (d, i) => watercolorColors[i % watercolorColors.length]);

    // 7. Create labels with black text
    const label = svg
      .selectAll('text')
      .data(bubbles)
      .enter()
      .append('text')
      .text(d => d.name)
      .attr('text-anchor', 'middle')
      .attr('alignment-baseline', 'middle')
      .attr('font-size', '10px')
      .style('pointer-events', 'none')
      .style('fill', '#000');  // Black text

      // Legend
    const legend = svg.append('g')
      .attr('transform', `translate(${width - 150}, 20)`);

    bubbles.forEach((bubble, i) => {
      legend.append('circle')
        .attr('cx', 10)
        .attr('cy', i * 20)
        .attr('r', 5)
        .attr('fill', watercolorColors[i % watercolorColors.length]);

      legend.append('text')
        .attr('x', 20)
        .attr('y', i * 20 + 5)
        .text(bubble.name) // Use the actual category name
        .attr('font-size', '12px')
        .attr('fill', '#000');
    });

    // 8. Update positions on tick
    function ticked() {
      node
        .attr('cx', d => d.x)
        .attr('cy', d => d.y);

      label
        .attr('x', d => d.x)
        .attr('y', d => d.y);
    }

    // 9. Tooltip setup
    const tooltip = d3.select(tooltipRef.current)
      .style('position', 'absolute')
      .style('visibility', 'hidden')
      .style('background-color', '#fff')
      .style('border', '1px solid #ccc')
      .style('padding', '5px')
      .style('border-radius', '3px')
      .style('font-size', '12px')
      .style('pointer-events', 'none');

    // Click Effect to Expand Bubble to Show Trends within
    node.on('click', (event, d) => {
      // Clear any existing expanded bubble group
      svg.selectAll('.expanded-bubble').remove();

      // Hide the clicked bubble
      d3.select(event.target).style('visibility', 'hidden');

      // Hide all labels
      label.style('visibility', 'hidden');

      // Create a group for the expanded bubble
      const expandedBubble = svg.append('g')
        .attr('class', 'expanded-bubble');

      // Add a lighter shade to the clicked bubble
      d3.select(event.target)
        .attr('fill', d3.color(watercolorColors[bubbles.indexOf(d) % watercolorColors.length]).brighter(1));

      // Placeholder trends within the clicked bubble
      const placeholderTrends = [
        { name: 'Trend 1', value: 30 },
        { name: 'Trend 2', value: 20 },
        { name: 'Trend 3', value: 15 },
        { name: 'Trend 4', value: 10 },
        { name: 'Trend 5', value: 5 }
      ];

      // Scale for inner bubbles
      const innerRadiusScale = d3.scaleSqrt()
        .domain([0, d3.max(placeholderTrends, t => t.value)])
        .range([5, radiusScale(d.value) / 2]); // Inner bubbles fit inside expanded bubble

      // Move other bubbles out of the way
      const expandedRadius = radiusScale(d.value) * 3; // Expanded size for the clicked bubble
      const centerX = width / 2;
      const centerY = height / 2;

      simulation
        .force('x', d3.forceX(b => (b === d ? centerX : b.x > centerX ? centerX + expandedRadius : centerX - expandedRadius)).strength(0.5))
        .force('y', d3.forceY(b => (b === d ? centerY : b.y > centerY ? centerY + expandedRadius : centerY - expandedRadius)).strength(0.5))
        .alpha(1)
        .restart();

      // Add the expanded bubble as a large circle
      expandedBubble.append('circle')
        .attr('cx', centerX)
        .attr('cy', centerY)
        .attr('r', expandedRadius)
        .attr('fill', d3.color(watercolorColors[bubbles.indexOf(d) % watercolorColors.length]).brighter(1))
        .attr('stroke', '#333')
        .attr('stroke-width', 1.5)
        .style('opacity', 0.5);

      // Force simulation for inner bubbles
      const innerSimulation = d3.forceSimulation(placeholderTrends)
        .force('charge', d3.forceManyBody().strength(5))
        .force('center', d3.forceCenter(centerX, centerY))
        .force('collision', d3.forceCollide(t => innerRadiusScale(t.value) + 2))
        .on('tick', () => {
          innerNode
      .attr('cx', t => t.x)
      .attr('cy', t => t.y);

          innerLabel
      .attr('x', t => t.x)
      .attr('y', t => t.y);
        });

      // Add inner bubbles for trends
      const innerNode = expandedBubble.selectAll('circle.inner')
        .data(placeholderTrends)
        .enter()
        .append('circle')
        .attr('class', 'inner')
        .attr('r', t => innerRadiusScale(t.value))
        .attr('fill', (t, i) => watercolorColors[i % watercolorColors.length])
        .attr('stroke', '#333')
        .attr('stroke-width', 1.5)
        .style('opacity', 0.8);

      // Add labels for inner bubbles
      const innerLabel = expandedBubble.selectAll('text.inner')
        .data(placeholderTrends)
        .enter()
        .append('text')
        .attr('class', 'inner')
        .text(t => t.name)
        .attr('text-anchor', 'middle')
        .attr('alignment-baseline', 'middle')
        .attr('font-size', '10px')
        .style('pointer-events', 'none')
        .style('fill', '#000');

      // Add a close button to return to the original view
      expandedBubble.append('text')
        .attr('x', centerX)
        .attr('y', centerY + expandedRadius + 20)
        .attr('text-anchor', 'middle')
        .attr('font-size', '16px')
        .attr('fill', '#ff0000')
        .style('cursor', 'pointer')
        .text('Close')
        .on('click', () => {
          expandedBubble.remove(); // Remove the expanded bubble group
          d3.select(event.target)
      .attr('fill', watercolorColors[bubbles.indexOf(d) % watercolorColors.length]); // Reset color

          // Reset simulation forces
          simulation
      .force('x', d3.forceX(width / 2).strength(0.05))
      .force('y', d3.forceY(height / 2).strength(0.05))
      .alpha(1)
      .restart();

          // Show the clicked bubble again
          d3.select(event.target).style('visibility', 'visible');

          // Show all labels again
          label.style('visibility', 'visible');
        });
    });
    // Animation Effect
    node.transition()
      .duration(1000)
      .attr('r', d => radiusScale(d.value));

    node.on('mouseover', (event, d) => {
      d3.select(event.target)
        .transition()
        .duration(200)
        .attr('r', radiusScale(d.value) * 1.2); // Enlarge on hover
    })
    .on('mouseout', (event, d) => {
      d3.select(event.target)
        .transition()
        .duration(200)
        .attr('r', radiusScale(d.value)); // Reset size
    });

    const totalVolume = d3.sum(bubbles, d => d.value);
    // Hover effects to show both volume and percentage
    node
    .on('mouseover', (event, d) => {
      const percentage = ((d.value / totalVolume) * 100).toFixed(2);
      tooltip.style('visibility', 'visible')
        .text(`Category: ${d.name} - Volume: ${d.value} (${percentage}%)`)
        .style('left', `${event.pageX + 10}px`)
        .style('top', `${event.pageY + 10}px`)
        .style('background-color', '#333')
        .style('color', '#fff')
        .style('padding', '10px')
        .style('border-radius', '5px')
        .style('box-shadow', '0px 4px 6px rgba(0, 0, 0, 0.1)');

      d3.select(event.target)
        .transition()
        .duration(200)
        .attr('r', radiusScale(d.value) * 1.2); // Enlarge on hover
    })
    .on('mouseout', (event, d) => {
      tooltip.style('visibility', 'hidden')
      .style('background-color', '#333')
      .style('color', '#fff')
      .style('padding', '10px')
      .style('border-radius', '5px')
      .style('box-shadow', '0px 4px 6px rgba(0, 0, 0, 0.1)');

      d3.select(event.target)
        .transition()
        .duration(200)
        .attr('r', radiusScale(d.value)); // Reset size
    });
  }, [data]);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
      <h2 style={{ textAlign: 'center' }}>{chartTitle} Bubble Chart</h2>
      <div
        style={{
          border: '2px solid #ccc', // Add a border
          borderRadius: '10px', // Optional: rounded corners
          padding: '10px', // Add padding inside the border
          boxShadow: '0px 4px 6px rgba(0, 0, 0, 0.1)', // Optional: shadow for better appearance
          backgroundColor: '#f9f9f9', // Optional: background color
        }}
      >
        <svg ref={svgRef} width={600} height={600} />
      </div>
      <div ref={tooltipRef}></div>
    </div>
  );
};

export default BubbleChart;
