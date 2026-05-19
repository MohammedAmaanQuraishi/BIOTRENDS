export const runAnalysis = async (filePath) => {
    const res = await fetch("http://127.0.0.1:8000/api/analyze/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ file_path: filePath })
    });

    return await res.json();
};