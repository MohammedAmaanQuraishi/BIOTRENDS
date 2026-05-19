import React, { useState } from "react";
import { runAnalysis } from "../api/api";

export default function Dashboard() {

    const [file, setFile] = useState("");
    const [result, setResult] = useState([]);

    const handleRun = async () => {
        const res = await runAnalysis(file);
        setResult(res.results);
    };

    return (
        <div>
            <h2>PubMed Trend Forecast</h2>

            <input
                placeholder="Enter CSV path"
                onChange={(e) => setFile(e.target.value)}
            />

            <button onClick={handleRun}>Run Analysis</button>

            <pre>{JSON.stringify(result, null, 2)}</pre>
        </div>
    );
}