import { useState } from "react";
import {
  BarChart3,
  Search,
  FileText,
  Database,
  BrainCircuit,
  ArrowRight,
  Sparkles,
  ShieldCheck,
  TrendingUp,
} from "lucide-react";

import "./App.css";

const API_URL = "http://127.0.0.1:8000";

const suggestedQuestions = [
  {
    category: "Profitability",
    question: "What was the operating profit percentage in 2026?",
  },
  {
    category: "Earnings",
    question: "What was Infosys basic EPS in 2026?",
  },
  {
    category: "Quarterly Analysis",
    question: "What was the gross profit / revenue percentage in Q3 2026?",
  },
];

function App() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [source, setSource] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const askQuestion = async (selectedQuestion = question) => {
    if (!selectedQuestion.trim()) {
      return;
    }

    setQuestion(selectedQuestion);
    setLoading(true);
    setAnswer("");
    setSource("");
    setError("");

    try {
      const response = await fetch(`${API_URL}/ask`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          question: selectedQuestion,
        }),
      });

      if (!response.ok) {
        throw new Error("API request failed");
      }

      const data = await response.json();

      setAnswer(data.answer || "No answer was returned.");

      if (data.sources && data.sources.length > 0) {
        setSource(data.sources[0]);
      } else {
        setSource("");
      }
    } catch (err) {
      console.error(err);

      setError(
        "Unable to connect to the financial intelligence service. Please make sure the FastAPI backend is running."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    askQuestion();
  };

  return (
    <div className="app">

      {/* ================= HEADER ================= */}

      <header className="navbar">

        <div className="brand">

          <div className="brand-icon">
            <BarChart3 size={22} />
          </div>

          <div>
            <div className="brand-name">
              Infosys Financial Intelligence
            </div>

            <div className="brand-subtitle">
              Financial Report Analysis Platform
            </div>
          </div>

        </div>

        <div className="header-status">
          <span className="status-dot"></span>
          Knowledge Base Online
        </div>

      </header>


      {/* ================= MAIN ================= */}

      <main className="container">

        {/* HERO */}

        <section className="hero">

          <div className="hero-content">

            <div className="eyebrow">
              <Sparkles size={16} />
              FINANCIAL INTELLIGENCE
            </div>

            <h1>
              Understand financial reports
              <span> through natural language.</span>
            </h1>

            <p>
              Ask questions about Infosys financial performance and receive
              source-grounded answers from indexed quarterly and annual
              financial reports.
            </p>

            <div className="trust-badge">
              <ShieldCheck size={17} />
              Answers grounded in indexed financial reports
            </div>

          </div>

        </section>


        {/* ================= STATISTICS ================= */}

        <section className="stats-grid">

          <div className="stat-card">

            <div className="stat-icon">
              <FileText size={21} />
            </div>

            <div>
              <div className="stat-value">
                4
              </div>

              <div className="stat-label">
                Financial Reports
              </div>
            </div>

          </div>


          <div className="stat-card">

            <div className="stat-icon">
              <Database size={21} />
            </div>

            <div>
              <div className="stat-value">
                111
              </div>

              <div className="stat-label">
                Indexed Chunks
              </div>
            </div>

          </div>


          <div className="stat-card">

            <div className="stat-icon">
              <BrainCircuit size={21} />
            </div>

            <div>
              <div className="stat-value">
               Llama 3.2
              </div>

              <div className="stat-label">
                Reasoning Model
              </div>
            </div>

          </div>


          <div className="stat-card">

            <div className="stat-icon">
              <TrendingUp size={21} />
            </div>

            <div>
              <div className="stat-value">
                FY2026
              </div>

              <div className="stat-label">
                Report Coverage
              </div>
            </div>

          </div>

        </section>


        {/* ================= QUESTION WORKSPACE ================= */}

        <section className="workspace">

          <div className="section-heading">

            <div>

              <div className="section-kicker">
                FINANCIAL RESEARCH
              </div>

              <h2>
                Ask a financial question
              </h2>

              <p>
                Query the indexed Infosys financial reports using natural
                language.
              </p>

            </div>

          </div>


          {/* SEARCH BOX */}

          <form
            className="question-box"
            onSubmit={handleSubmit}
          >

            <div className="search-icon">
              <Search size={22} />
            </div>

            <input
              type="text"
              value={question}
              onChange={(event) =>
                setQuestion(event.target.value)
              }
              placeholder="e.g. What was the operating profit percentage in 2026?"
            />

            <button
              type="submit"
              disabled={loading}
            >

              {loading ? (
                "Analyzing..."
              ) : (
                <>
                  Ask
                  <ArrowRight size={18} />
                </>
              )}

            </button>

          </form>


          {/* ================= SUGGESTED QUESTIONS ================= */}

          <div className="suggestions">

            <div className="suggestion-title">
              Suggested questions
            </div>

            <div className="suggestion-grid">

              {suggestedQuestions.map(
                (item, index) => (

                  <button
                    className="suggestion-card"
                    key={index}
                    onClick={() =>
                      askQuestion(item.question)
                    }
                  >

                    <span className="suggestion-category">
                      {item.category}
                    </span>

                    <span className="suggestion-question">
                      {item.question}
                    </span>

                    <ArrowRight size={17} />

                  </button>

                )
              )}

            </div>

          </div>


          {/* ================= ANSWER ================= */}

          {(loading || answer || error) && (

            <div className="answer-section">

              <div className="answer-header">

                <div>

                  <div className="section-kicker">
                    AI ANALYSIS
                  </div>

                  <h2>
                    Source-grounded response
                  </h2>

                </div>

                {!loading && !error && answer && (
                  <div className="verified">
                    <ShieldCheck size={16} />
                    Verified against reports
                  </div>
                )}

              </div>


              <div className="answer-card">

                {/* LOADING */}

                {loading && (

                  <div className="loading">

                    <div className="loader"></div>

                    <span>
                      Analyzing the financial reports...
                    </span>

                  </div>

                )}


                {/* ERROR */}

                {!loading && error && (

                  <div className="error">
                    {error}
                  </div>

                )}


                {/* ANSWER */}

                {!loading && !error && answer && (

                  <>

                    <div className="answer-text">
                      {answer}
                    </div>


                    {source && (

                      <div className="source">

                        <FileText size={16} />

                        <span>
                          Source
                        </span>

                        <strong>
                          {source}
                        </strong>

                      </div>

                    )}

                  </>

                )}

              </div>

            </div>

          )}

        </section>


        {/* ================= REPORTS ================= */}

        <section className="reports">

          <div className="section-heading">

            <div>

              <div className="section-kicker">
                KNOWLEDGE BASE
              </div>

              <h2>
                Indexed financial reports
              </h2>

            </div>

          </div>


          <div className="report-grid">

            {[
              "Q1 2026 Financial Report",
              "Q2 2026 Financial Report",
              "Q3 2026 Financial Report",
              "FY2026 Additional Information",
            ].map(
              (report, index) => (

                <div
                  className="report-card"
                  key={report}
                >

                  <div className="report-number">
                    0{index + 1}
                  </div>

                  <FileText size={20} />

                  <div>

                    <div className="report-name">
                      {report}
                    </div>

                    <div className="report-status">
                      Indexed and available
                    </div>

                  </div>

                </div>

              )
            )}

          </div>

        </section>

      </main>


      {/* ================= FOOTER ================= */}

      <footer>

        <div>
          <strong>
            Infosys Financial Intelligence
          </strong>

          <span>
            {" "}• Retrieval-Augmented Generation
          </span>
        </div>

        <div>
          Developed as part of the{" "}
          <strong>
            HCLTech × The Economic Times
          </strong>{" "}
          AI Skills for the Future program.
        </div>

      </footer>

    </div>
  );
}

export default App;