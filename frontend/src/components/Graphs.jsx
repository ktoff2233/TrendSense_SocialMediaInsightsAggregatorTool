import '../styles/Graphs.css';

function Graphs({ labels = [] }) {
  return (
    <div className="graphs">
      {labels.map((label, index) => (
        <div key={index} className="graph-wrapper">
          <h4 className="graph-title">{label}</h4>
          <div className="graph">
            {/* You can add actual chart code here later */}
          </div>
        </div>
      ))}
    </div>
  );
}

export default Graphs;