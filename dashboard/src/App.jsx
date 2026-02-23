import { useState, useEffect } from 'react'
import { Mic, Play, Square, Settings, BarChart3, MessageSquare, Activity, Volume2 } from 'lucide-react'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, AreaChart, Area } from 'recharts'
import './App.css'

function App() {
    const [isRecording, setIsRecording] = useState(false)
    const [data, setData] = useState(null)
    const [loading, setLoading] = useState(false)
    const [timer, setTimer] = useState(0)

    useEffect(() => {
        let interval
        if (isRecording) {
            interval = setInterval(() => setTimer(t => t + 1), 1000)
        } else {
            setTimer(0)
        }
        return () => clearInterval(interval)
    }, [isRecording])

    const startRecording = async () => {
        setIsRecording(true)
        setLoading(true)
        try {
            const response = await fetch('/api/record-and-analyze?duration=5')
            const result = await response.json()
            setData(result)
        } catch (error) {
            console.error("Error direct recording:", error)
        } finally {
            setIsRecording(false)
            setLoading(false)
        }
    }

    return (
        <div className="container">
            <header className="header">
                <div className="logo">
                    <Activity className="icon-pulse" />
                    <h1>VocalFlow</h1>
                </div>
                <div className="status-badge">
                    {isRecording ? <span className="recording">● Recording</span> : <span>System Ready</span>}
                </div>
            </header>

            <main className="dashboard">
                <section className="controls-card">
                    <div className="recorder-ui">
                        <div className={`mic-button ${isRecording ? 'active' : ''}`} onClick={!isRecording ? startRecording : null}>
                            <Mic size={48} />
                            {isRecording && <div className="ripple"></div>}
                        </div>
                        <p className="timer">{Math.floor(timer / 60)}:{(timer % 60).toString().padStart(2, '0')}</p>
                        <p className="instruction">
                            {isRecording ? "Analyze your speech flow..." : "Click to start 5s analysis"}
                        </p>
                    </div>
                </section>

                {data && (
                    <div className="results-grid">
                        <section className="stats-card">
                            <h3>Overall Score</h3>
                            <div className="score-ring">
                                <span className="score">{data.results.overall}</span>
                                <span className="total">/100</span>
                            </div>
                        </section>

                        <section className="stats-card">
                            <h3>Speech Metrics</h3>
                            <div className="metrics-list">
                                <div className="metric-item">
                                    <div className="metric-header">
                                        <Activity size={16} />
                                        <span>Pace</span>
                                    </div>
                                    <div className="metric-value">{data.results.metrics.pace.value} WPM</div>
                                    <div className="metric-score" style={{ width: `${data.results.metrics.pace.score}%` }}></div>
                                </div>
                                <div className="metric-item">
                                    <div className="metric-header">
                                        <MessageSquare size={16} />
                                        <span>Clarity</span>
                                    </div>
                                    <div className="metric-value">{data.results.metrics.clarity.value} Fillers</div>
                                    <div className="metric-score" style={{ width: `${data.results.metrics.clarity.score}%` }}></div>
                                </div>
                                <div className="metric-item">
                                    <div className="metric-header">
                                        <Volume2 size={16} />
                                        <span>Energy</span>
                                    </div>
                                    <div className="metric-value">Consistency</div>
                                    <div className="metric-score" style={{ width: `${data.results.metrics.energy.score}%` }}></div>
                                </div>
                            </div>
                        </section>

                        <section className="transcription-card">
                            <h3>Transcription</h3>
                            <div className="transcription-text">
                                {data.transcription.text}
                            </div>
                        </section>

                        <section className="feedback-card">
                            <h3>Feedback</h3>
                            <ul className="feedback-list">
                                <li>{data.results.metrics.pace.feedback}</li>
                                <li>{data.results.metrics.clarity.feedback}</li>
                                <li>{data.results.metrics.energy.feedback}</li>
                            </ul>
                        </section>
                    </div>
                )}
            </main>
        </div>
    )
}

export default App
