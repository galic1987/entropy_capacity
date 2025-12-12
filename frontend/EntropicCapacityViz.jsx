import React, { useState, useEffect, useRef, useMemo } from 'react';

// --- UTILITIES ---

const useAnimationFrame = (callback, deps = []) => {
  const requestRef = useRef();
  const previousTimeRef = useRef();
  
  useEffect(() => {
    const animate = (time) => {
      if (previousTimeRef.current !== undefined) {
        const deltaTime = time - previousTimeRef.current;
        callback(deltaTime, time);
      }
      previousTimeRef.current = time;
      requestRef.current = requestAnimationFrame(animate);
    };
    requestRef.current = requestAnimationFrame(animate);
    return () => cancelAnimationFrame(requestRef.current);
  }, deps);
};

// --- SUB-COMPONENTS ---

// 1. Interactive ABP Visualization
const ABPVisualization = ({ width = 2, layers = 4, activeLayer = -1, showFlow = false, onNodeClick }) => {
  const [particles, setParticles] = useState([]);
  const [hoveredNode, setHoveredNode] = useState(null);
  const [selectedNode, setSelectedNode] = useState(null);
  
  const nodeRadius = 18;
  const layerSpacing = 120;
  const nodeSpacing = 60;
  
  const getLayerNodes = (layerIndex) => {
    if (layerIndex === 0 || layerIndex === layers - 1) return 1;
    return width;
  };
  
  const getNodePosition = (layerIndex, nodeIndex) => {
    const numNodes = getLayerNodes(layerIndex);
    const totalWidth = (numNodes - 1) * nodeSpacing;
    const startX = 250 - totalWidth / 2;
    return {
      x: startX + nodeIndex * nodeSpacing,
      y: 60 + layerIndex * layerSpacing
    };
  };
  
  // Memoize edges to avoid recalculation
  const edges = useMemo(() => {
    const e = [];
    for (let l = 0; l < layers - 1; l++) {
      const currentNodes = getLayerNodes(l);
      const nextNodes = getLayerNodes(l + 1);
      for (let i = 0; i < currentNodes; i++) {
        for (let j = 0; j < nextNodes; j++) {
          const from = getNodePosition(l, i);
          const to = getNodePosition(l + 1, j);
          e.push({ 
            from, to, 
            layer: l, 
            fromIdx: i, 
            toIdx: j,
            id: `edge-${l}-${i}-${j}` 
          });
        }
      }
    }
    return e;
  }, [width, layers]);

  // Determine highlighted paths based on selection
  const isPathHighlighted = (edge) => {
    if (!selectedNode) return false;
    const { l, idx } = selectedNode;
    
    // Forward path
    if (edge.layer === l && edge.fromIdx === idx) return true;
    // Backward path
    if (edge.layer === l - 1 && edge.toIdx === idx) return true;
    
    return false;
  };

  useAnimationFrame((delta, time) => {
    if (showFlow) {
      setParticles(prev => {
        const newParticles = prev
          .map(p => ({ ...p, progress: p.progress + delta * 0.001 }))
          .filter(p => p.progress < 1);
        
        // Spawn probability
        if (Math.random() < 0.1 && newParticles.length < 30) {
          // Prefer spawning on highlighted paths if any
          const validEdges = selectedNode 
            ? edges.filter(isPathHighlighted)
            : edges;
            
          if (validEdges.length > 0) {
            const edge = validEdges[Math.floor(Math.random() * validEdges.length)];
            newParticles.push({ ...edge, progress: 0, particleId: time + Math.random() });
          }
        }
        return newParticles;
      });
    }
  }, [showFlow, edges, selectedNode]);
  
  return (
    <svg viewBox="0 0 500 550" className="w-full h-full select-none">
      <defs>
        <linearGradient id="edgeGradient" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stopColor="#06b6d4" stopOpacity="0.3" />
          <stop offset="100%" stopColor="#8b5cf6" stopOpacity="0.3" />
        </linearGradient>
        <filter id="glow">
          <feGaussianBlur stdDeviation="2.5" result="coloredBlur"/>
          <feMerge>
            <feMergeNode in="coloredBlur"/>
            <feMergeNode in="SourceGraphic"/>
          </feMerge>
        </filter>
      </defs>
      
      {/* Edges */}
      {edges.map((edge) => {
        const highlighted = isPathHighlighted(edge);
        return (
          <line
            key={edge.id}
            x1={edge.from.x} y1={edge.from.y}
            x2={edge.to.x} y2={edge.to.y}
            stroke={highlighted ? "#22d3ee" : "url(#edgeGradient)"}
            strokeWidth={highlighted ? 3 : 1.5}
            strokeOpacity={highlighted ? 1 : 0.4}
            filter={highlighted ? "url(#glow)" : "none"}
            className="transition-all duration-300"
          />
        );
      })}
      
      {/* Flow particles */}
      {particles.map(p => {
        const x = p.from.x + (p.to.x - p.from.x) * p.progress;
        const y = p.from.y + (p.to.y - p.from.y) * p.progress;
        return (
          <circle
            key={p.particleId}
            cx={x} cy={y}
            r={3}
            fill="#fff"
            filter="url(#glow)"
            opacity={0.8}
          />
        );
      })}
      
      {/* Nodes */}
      {Array.from({ length: layers }).map((_, l) =>
        Array.from({ length: getLayerNodes(l) }).map((_, idx) => {
          const pos = getNodePosition(l, idx);
          const isHovered = hoveredNode?.l === l && hoveredNode?.idx === idx;
          const isSelected = selectedNode?.l === l && selectedNode?.idx === idx;
          
          return (
            <g 
              key={`${l}-${idx}`}
              onMouseEnter={() => setHoveredNode({l, idx})}
              onMouseLeave={() => setHoveredNode(null)}
              onClick={() => {
                const newNode = {l, idx};
                setSelectedNode(prev => (prev?.l === l && prev?.idx === idx) ? null : newNode);
                if(onNodeClick) onNodeClick(l, idx);
              }}
              style={{ cursor: 'pointer' }}
            >
              {/* Glow effect on hover/select */}
              <circle
                cx={pos.x} cy={pos.y}
                r={nodeRadius + 6}
                fill="transparent"
                stroke={isSelected ? "#22d3ee" : (isHovered ? "#8b5cf6" : "transparent")}
                strokeWidth={2}
                opacity={0.6}
                className="transition-all duration-200"
              />
              
              <circle
                cx={pos.x} cy={pos.y}
                r={nodeRadius}
                fill={isSelected ? "#0891b2" : "#0f172a"}
                stroke={isSelected ? "#22d3ee" : "#334155"}
                strokeWidth={2}
              />
              <text
                x={pos.x} y={pos.y + 4}
                textAnchor="middle"
                fill={isSelected ? "white" : "#64748b"}
                fontSize="12"
                fontFamily="monospace"
                pointerEvents="none"
              >
                {l === 0 ? 's' : l === layers - 1 ? 't' : `${idx + 1}`}
              </text>
            </g>
          );
        })
      )}
      
      {/* Labels */}
      {Array.from({ length: layers }).map((_, i) => (
        <text
          key={`label-${i}`}
          x="30" y={65 + i * layerSpacing}
          fill="#64748b"
          fontSize="10"
          fontFamily="monospace"
        >
          LAYER {i}
        </text>
      ))}
    </svg>
  );
};

// 2. Interactive Spectrum Analyzer
const SpectrumAnalyzer = ({ eigenvalues, maxEntropy }) => {
  const [hoveredBar, setHoveredBar] = useState(null);
  
  // Calculate Entropy
  const entropy = -eigenvalues.reduce((sum, p) => 
    p > 1e-10 ? sum + p * Math.log2(p) : sum, 0
  );
  
  const theoreticalMax = Math.log2(eigenvalues.length);
  const capacityUsage = (entropy / theoreticalMax) * 100;

  return (
    <div className="bg-slate-900/80 backdrop-blur rounded-xl border border-slate-700 p-6 flex flex-col h-full shadow-xl">
      <div className="flex justify-between items-start mb-6">
        <div>
          <h3 className="text-cyan-400 font-bold font-mono text-lg">Spectrum Analyzer</h3>
          <p className="text-slate-400 text-xs">Reduced Density Matrix $\rho_A$</p>
        </div>
        <div className="text-right">
          <div className="text-3xl font-mono font-bold text-white tracking-tighter">
            {entropy.toFixed(2)} <span className="text-sm text-slate-500 font-normal">bits</span>
          </div>
          <div className="text-xs text-slate-500 mt-1">
            Entropic Capacity Usage: <span className={capacityUsage > 90 ? "text-red-400" : "text-emerald-400"}>{capacityUsage.toFixed(0)}%</span>
          </div>
        </div>
      </div>

      {/* Visualization Area */}
      <div className="flex-grow flex items-end justify-center gap-2 mb-2 relative h-48">
        {eigenvalues.map((val, i) => (
          <div 
            key={i} 
            className="flex-1 flex flex-col items-center group relative"
            onMouseEnter={() => setHoveredBar(i)}
            onMouseLeave={() => setHoveredBar(null)}
          >
            {/* Tooltip */}
            <div className={`absolute bottom-full mb-2 bg-slate-800 text-white text-xs p-2 rounded border border-slate-600 transition-opacity whitespace-nowrap z-10 ${hoveredBar === i ? 'opacity-100' : 'opacity-0 pointer-events-none'}`}>
              λ_{i+1} = {val.toFixed(4)}
            </div>
            
            <div 
              className="w-full rounded-t transition-all duration-500 ease-out hover:brightness-110 cursor-help"
              style={{
                height: `${Math.max(val * 100, 2)}%`,
                background: `linear-gradient(to top, ${i % 2 ? '#06b6d4' : '#8b5cf6'}, #1e1b4b)`,
                opacity: 0.8 + val * 0.2
              }}
            />
            <div className="h-1 w-full bg-slate-700 mt-1 rounded-full opacity-50"></div>
          </div>
        ))}
      </div>
      
      {/* X-Axis Labels */}
      <div className="flex justify-between text-xs text-slate-500 font-mono px-2 border-t border-slate-700/50 pt-2">
        <span>i=1</span>
        <span>Schmidt Index</span>
        <span>i={eigenvalues.length}</span>
      </div>

      {/* Legend / Info */}
      <div className="mt-6 p-3 bg-slate-950/50 rounded border border-slate-800 text-xs text-slate-400">
        <div className="flex justify-between mb-1">
          <span>Max Possible (log D):</span>
          <span className="font-mono text-white">{theoreticalMax.toFixed(2)}</span>
        </div>
        <div className="w-full bg-slate-800 h-1.5 rounded-full overflow-hidden">
          <div 
            className="h-full bg-cyan-500 transition-all duration-500"
            style={{ width: `${capacityUsage}%` }}
          />
        </div>
      </div>
    </div>
  );
};

// 3. Interactive MPS with Clickable Bonds
const MPSInteractive = ({ bondDimension, sites = 4, activeCut, onCutClick }) => {
  return (
    <div className="relative w-full h-48 select-none">
      <svg viewBox="0 0 500 200" className="w-full h-full">
        <defs>
          <filter id="tensorGlow">
            <feGaussianBlur stdDeviation="3" result="coloredBlur"/>
            <feMerge>
              <feMergeNode in="coloredBlur"/>
              <feMergeNode in="SourceGraphic"/>
            </feMerge>
          </filter>
        </defs>

        {/* Bonds (Clickable Areas) */}
        {Array.from({ length: sites - 1 }).map((_, i) => {
          const x1 = 80 + i * 100 + 25;
          const x2 = 80 + (i + 1) * 100 - 25;
          const isActive = activeCut === i;
          
          return (
            <g 
              key={`bond-${i}`} 
              onClick={() => onCutClick(i)}
              className="cursor-pointer group"
            >
              {/* Invisible Hit Area for easier clicking */}
              <rect x={x1} y={60} width={x2-x1} height={80} fill="transparent" />
              
              {/* The Bond Line */}
              <line
                x1={x1} y1={100}
                x2={x2} y2={100}
                stroke={isActive ? "#ef4444" : "#475569"}
                strokeWidth={isActive ? 6 : 4}
                className="transition-colors duration-300 group-hover:stroke-red-400"
              />
              
              {/* Scissor / Cut Icon on Hover/Active */}
              <g 
                transform={`translate(${(x1+x2)/2}, 85)`} 
                opacity={isActive ? 1 : 0}
                className="transition-opacity duration-300 group-hover:opacity-100"
              >
                <text 
                  textAnchor="middle" 
                  fill="#ef4444" 
                  fontSize="16"
                  style={{ textShadow: '0 0 10px rgba(239, 68, 68, 0.5)' }}
                >
                  ✂
                </text>
              </g>
              
              {/* Dimension Label */}
              <text
                x={(x1 + x2) / 2} y={125}
                textAnchor="middle"
                fill={isActive ? "#f87171" : "#64748b"}
                fontSize="10"
                fontFamily="monospace"
              >
                D={bondDimension}
              </text>
            </g>
          );
        })}

        {/* Tensors */}
        {Array.from({ length: sites }).map((_, i) => {
          const x = 80 + i * 100;
          return (
            <g key={`tensor-${i}`}>
              <line x1={x} y1={125} x2={x} y2={160} stroke="#475569" strokeWidth="2" />
              <rect
                x={x - 25} y={75}
                width={50} height={50}
                rx={6}
                fill="#1e293b"
                stroke="#3b82f6"
                strokeWidth="2"
                filter="url(#tensorGlow)"
              />
              <text
                x={x} y={105}
                textAnchor="middle"
                fill="white"
                fontSize="14"
                fontWeight="bold"
                fontFamily="monospace"
                pointerEvents="none"
              >
                A{i+1}
              </text>
            </g>
          );
        })}
      </svg>
    </div>
  );
};

// --- MAIN APPLICATION ---

export default function EntropicCapacityViz() {
  // State
  const [activeSection, setActiveSection] = useState('abp'); // abp, mps, theory
  const [abpWidth, setAbpWidth] = useState(2);
  const [activeCut, setActiveCut] = useState(1); // Index of the cut bond
  const [isAnimating, setIsAnimating] = useState(false);
  const [polynomialType, setPolynomialType] = useState('easy'); // easy, hard

  // Derived State
  const bondDimension = abpWidth; // Direct mapping in our model
  
  // Fake Spectrum Generator based on Width & Type
  const spectrum = useMemo(() => {
    let vals = [];
    if (polynomialType === 'easy') {
      // Area Law: One dominant value, fast decay
      vals = Array(bondDimension * 2).fill(0).map((_, i) => Math.exp(-i * 1.5));
    } else {
      // Volume Law: Flat spectrum up to bond dimension
      vals = Array(bondDimension * 2).fill(0).map((_, i) => i < bondDimension ? 1.0 : 0.05);
      // Add noise
      vals = vals.map(v => v * (0.9 + Math.random() * 0.2));
    }
    // Normalize
    const sum = vals.reduce((a, b) => a + b, 0);
    return vals.map(v => v / sum);
  }, [bondDimension, polynomialType]);

  // Walkthrough Logic
  useEffect(() => {
    if (!isAnimating) return;
    
    const interval = setInterval(() => {
      setAbpWidth(w => w >= 5 ? 2 : w + 1);
    }, 2000);
    
    return () => clearInterval(interval);
  }, [isAnimating]);

  return (
    <div className="min-h-screen bg-slate-950 text-white font-sans selection:bg-cyan-500/30">
      
      {/* Navigation Bar */}
      <nav className="border-b border-slate-800 bg-slate-950/80 backdrop-blur sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center gap-2">
              <div className="w-6 h-6 bg-gradient-to-tr from-cyan-500 to-violet-500 rounded"></div>
              <span className="font-bold text-lg tracking-tight">EntropicCapacity<span className="text-cyan-400">Lab</span></span>
            </div>
            <div className="flex gap-4">
              {['abp', 'mps', 'theory'].map(tab => (
                <button
                  key={tab}
                  onClick={() => setActiveSection(tab)}
                  className={`px-3 py-1.5 rounded-md text-sm font-medium transition-colors ${
                    activeSection === tab 
                      ? 'bg-slate-800 text-white' 
                      : 'text-slate-400 hover:text-white'
                  }`}
                >
                  {tab.toUpperCase()}
                </button>
              ))}
            </div>
          </div>
        </div>
      </nav>

      {/* Main Content Area */}
      <main className="max-w-7xl mx-auto px-4 py-8 grid grid-cols-1 lg:grid-cols-12 gap-8">
        
        {/* Left Column: Visualization & Interaction */}
        <div className="lg:col-span-8 space-y-6">
          
          {/* Main Viewport */}
          <div className="bg-slate-900 rounded-2xl border border-slate-800 overflow-hidden relative min-h-[500px] shadow-2xl">
            <div className="absolute top-4 left-4 z-10 bg-slate-950/50 backdrop-blur px-3 py-1 rounded-full border border-slate-700/50 text-xs text-slate-400">
              {activeSection === 'abp' ? 'Algebraic Branching Program' : activeSection === 'mps' ? 'Matrix Product State' : 'Theoretical Framework'}
            </div>

            {activeSection === 'abp' && (
              <div className="h-full p-8">
                <ABPVisualization 
                  width={abpWidth} 
                  layers={5} 
                  showFlow={true} 
                  onNodeClick={(l, i) => console.log(l, i)}
                />
              </div>
            )}

            {activeSection === 'mps' && (
              <div className="h-full flex flex-col items-center justify-center p-8 bg-gradient-to-b from-slate-900 to-slate-950">
                <div className="w-full max-w-2xl mb-8">
                  <MPSInteractive 
                    bondDimension={abpWidth} 
                    sites={5} 
                    activeCut={activeCut} 
                    onCutClick={setActiveCut} 
                  />
                </div>
                
                <div className="w-full max-w-2xl">
                  <SpectrumAnalyzer 
                    eigenvalues={spectrum} 
                    maxEntropy={false}
                  />
                </div>
              </div>
            )}

            {activeSection === 'theory' && (
              <div className="p-10 prose prose-invert max-w-none">
                <h2 className="text-cyan-400">The Capacity Gap</h2>
                <p className="lead text-lg">
                  Why can't the Permanent be computed efficiently? We use <strong>Entropic Capacity</strong> as an obstruction.
                </p>
                <div className="grid grid-cols-2 gap-8 my-8">
                  <div className="bg-emerald-950/30 p-6 rounded-xl border border-emerald-500/20">
                    <h3 className="text-emerald-400 mt-0">Determinant (VP)</h3>
                    <p className="text-sm text-slate-300">
                      Admits a <strong>low-width</strong> ABP. This means its coefficient tensor can be represented as an MPS with <strong>small bond dimension</strong> (Polynomial).
                    </p>
                    <div className="mt-4 font-mono text-xs bg-emerald-900/20 p-2 rounded">
                      E_ABP ~ O(log n) [Area Law]
                    </div>
                  </div>
                  <div className="bg-rose-950/30 p-6 rounded-xl border border-rose-500/20">
                    <h3 className="text-rose-400 mt-0">Permanent (VNP)</h3>
                    <p className="text-sm text-slate-300">
                      Conjectured to require <strong>exponential width</strong>. As a tensor state, it obeys a <strong>Volume Law</strong> for entanglement.
                    </p>
                    <div className="mt-4 font-mono text-xs bg-rose-900/20 p-2 rounded">
                      E_ABP ~ Ω(n) [Volume Law]
                    </div>
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* Controls */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="bg-slate-900 p-6 rounded-xl border border-slate-800">
              <h4 className="text-sm font-bold text-slate-400 mb-4 uppercase tracking-wider">Parameters</h4>
              <div className="space-y-6">
                <div>
                  <div className="flex justify-between mb-2">
                    <span className="text-sm">Complexity / Width (w)</span>
                    <span className="font-mono text-cyan-400">{abpWidth}</span>
                  </div>
                  <input 
                    type="range" min="2" max="16" step="1"
                    value={abpWidth}
                    onChange={(e) => setAbpWidth(parseInt(e.target.value))}
                    className="w-full h-2 bg-slate-700 rounded-lg appearance-none cursor-pointer accent-cyan-500"
                  />
                </div>
                
                <div className="flex items-center justify-between">
                  <span className="text-sm text-slate-300">Auto-Walkthrough</span>
                  <button 
                    onClick={() => setIsAnimating(!isAnimating)}
                    className={`px-4 py-2 rounded text-xs font-bold transition-all ${isAnimating ? 'bg-red-500/20 text-red-400' : 'bg-slate-700 hover:bg-slate-600'}`}
                  >
                    {isAnimating ? 'STOP' : 'START'}
                  </button>
                </div>
              </div>
            </div>

            <div className="bg-slate-900 p-6 rounded-xl border border-slate-800">
              <h4 className="text-sm font-bold text-slate-400 mb-4 uppercase tracking-wider">Polynomial Class</h4>
              <div className="flex gap-2">
                <button
                  onClick={() => setPolynomialType('easy')}
                  className={`flex-1 py-3 rounded-lg border text-sm transition-all ${
                    polynomialType === 'easy' 
                      ? 'bg-emerald-500/10 border-emerald-500 text-emerald-400' 
                      : 'bg-slate-800 border-transparent text-slate-400 hover:border-slate-600'
                  }`}
                >
                  <div className="font-bold">EASY</div>
                  <div className="text-[10px] opacity-70">Determinant-like</div>
                </button>
                <button
                  onClick={() => setPolynomialType('hard')}
                  className={`flex-1 py-3 rounded-lg border text-sm transition-all ${
                    polynomialType === 'hard' 
                      ? 'bg-rose-500/10 border-rose-500 text-rose-400' 
                      : 'bg-slate-800 border-transparent text-slate-400 hover:border-slate-600'
                  }`}
                >
                  <div className="font-bold">HARD</div>
                  <div className="text-[10px] opacity-70">Permanent-like</div>
                </button>
              </div>
              <p className="mt-4 text-xs text-slate-500">
                Select a class to see how the theoretical entanglement spectrum behaves under capacity constraints.
              </p>
            </div>
          </div>
        </div>

        {/* Right Column: Narrative */}
        <div className="lg:col-span-4 space-y-6">
          <div className="bg-slate-900 p-6 rounded-xl border border-slate-800 h-full">
            <h3 className="text-xl font-bold text-white mb-6">Interactive Guide</h3>
            
            <div className="space-y-8 relative">
              {/* Timeline line */}
              <div className="absolute left-3 top-2 bottom-2 w-0.5 bg-slate-800"></div>

              {/* Step 1 */}
              <div className={`relative pl-10 transition-opacity ${activeSection === 'abp' ? 'opacity-100' : 'opacity-40'}`}>
                <div className={`absolute left-0 w-6 h-6 rounded-full border-4 border-slate-900 ${activeSection === 'abp' ? 'bg-cyan-500' : 'bg-slate-700'}`}></div>
                <h4 className="text-sm font-bold text-white mb-1">1. The Computational Path</h4>
                <p className="text-xs text-slate-400 leading-relaxed">
                  Calculations flow through layers. The <strong>width</strong> of the bottleneck determines how much "memory" the computation requires.
                </p>
                {activeSection !== 'abp' && (
                  <button onClick={() => setActiveSection('abp')} className="mt-2 text-xs text-cyan-400 hover:underline">Go to View</button>
                )}
              </div>

              {/* Step 2 */}
              <div className={`relative pl-10 transition-opacity ${activeSection === 'mps' ? 'opacity-100' : 'opacity-40'}`}>
                <div className={`absolute left-0 w-6 h-6 rounded-full border-4 border-slate-900 ${activeSection === 'mps' ? 'bg-violet-500' : 'bg-slate-700'}`}></div>
                <h4 className="text-sm font-bold text-white mb-1">2. The Quantum Cut</h4>
                <p className="text-xs text-slate-400 leading-relaxed">
                  We treat the polynomial's coefficients as a quantum state. Cutting the network reveals the <strong>Entanglement Entropy</strong>. 
                  Try clicking the red scissors in the view to cut different bonds!
                </p>
                {activeSection !== 'mps' && (
                  <button onClick={() => setActiveSection('mps')} className="mt-2 text-xs text-violet-400 hover:underline">Go to View</button>
                )}
              </div>

              {/* Step 3 */}
              <div className={`relative pl-10 transition-opacity ${activeSection === 'theory' ? 'opacity-100' : 'opacity-40'}`}>
                <div className={`absolute left-0 w-6 h-6 rounded-full border-4 border-slate-900 ${activeSection === 'theory' ? 'bg-fuchsia-500' : 'bg-slate-700'}`}></div>
                <h4 className="text-sm font-bold text-white mb-1">3. The Obstruction</h4>
                <p className="text-xs text-slate-400 leading-relaxed">
                  If <strong>Hard</strong> polynomials require huge width to maintain their volume-law entanglement, they cannot be compressed into the <strong>Easy</strong> low-width world.
                </p>
                {activeSection !== 'theory' && (
                  <button onClick={() => setActiveSection('theory')} className="mt-2 text-xs text-fuchsia-400 hover:underline">Go to View</button>
                )}
              </div>
            </div>

            <div className="mt-8 pt-6 border-t border-slate-800">
              <div className="text-xs text-slate-500 font-mono mb-2">CURRENT STATUS</div>
              <div className="bg-slate-950 p-3 rounded font-mono text-xs">
                {polynomialType === 'easy' ? (
                  <span className="text-emerald-400">
                    Spectrum: DECAYING<br/>
                    Capacity: LOW (Area Law)
                  </span>
                ) : (
                  <span className="text-rose-400">
                    Spectrum: FLAT<br/>
                    Capacity: HIGH (Volume Law)
                  </span>
                )}
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}
