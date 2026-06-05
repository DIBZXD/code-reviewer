import { useState } from "react"

export default function App() {
  const [code, setCode] = useState("")
  const [feedback, setFeedback] = useState("")
  const [loading, setLoading] = useState(false)

  async function handleReview() {
    setLoading(true)
    setFeedback("")
    const res = await fetch("http://127.0.0.1:5000/review", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ code })
    })
    const data = await res.json()
    setFeedback(data.feedback)
    setLoading(false)
  }

  return (
    <div style={{ padding: "2rem", fontFamily: "monospace" }}>
      <h1>Python Code Reviewer</h1>
      <textarea
        rows={10}
        cols={60}
        placeholder="Paste your Python code here..."
        value={code}
        onChange={e => setCode(e.target.value)}
      />
      <br />
      <button onClick={handleReview} disabled={loading}>
        {loading ? "Reviewing..." : "Review Code"}
      </button>
      <pre style={{ marginTop: "2rem", whiteSpace: "pre-wrap" }}>
        {feedback}
      </pre>
    </div>
  )
}