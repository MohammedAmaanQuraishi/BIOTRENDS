function loadData() {
    fetch("/api/analyze/")
    .then(res => res.json())
    .then(data => {
        let output = document.getElementById("output");

        output.innerHTML = "<h2>Top Topics</h2>";

        data.top_topics.forEach(t => {
            output.innerHTML += `
                <div style="border:1px solid #ccc; padding:10px; margin:10px;">
                    <h3>${t.topic_name}</h3>
                    <p>Growth: ${t.growth_pct}%</p>
                    <p>Forecast: ${t.forecast_2030}</p>
                </div>
            `;
        });
    });
}