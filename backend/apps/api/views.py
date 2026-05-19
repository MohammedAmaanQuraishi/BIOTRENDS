from django.http import JsonResponse
from django.shortcuts import render
from apps.ml.ml_loader import loader


# ==================================================
# 🏠 FRONTEND (HTML PAGE)
# ==================================================
def home(request):
    """
    Serves the frontend dashboard (index.html)
    """
    return render(request, "index.html")


# ==================================================
# 🔬 API ENDPOINT (ML ANALYSIS)
# ==================================================
def analyze(request):
    """
    Returns ML insights from preloaded pickle models
    with optional query filtering
    """

    try:
        # Get query from frontend
        query = request.GET.get("query", "").strip().lower()

        # Ensure loader is ready
        if not hasattr(loader, "models") or loader.models is None:
            return JsonResponse({
                "status": "error",
                "message": "ML models not loaded yet"
            })

        results_df = loader.models.get("results_df")

        if results_df is None:
            return JsonResponse({
                "status": "error",
                "message": "results_df.pkl not found in loader"
            })

        required_cols = ["topic_id", "topic_name", "growth_pct", "forecast_2030"]

        missing_cols = [c for c in required_cols if c not in results_df.columns]
        if missing_cols:
            return JsonResponse({
                "status": "error",
                "message": f"Missing columns: {missing_cols}"
            })

        # ==================================================
        # 🔍 CLEAN + FILTER DATA (FIXED PART)
        # ==================================================
        df = results_df.copy()

        # clean text safely
        df["topic_name"] = df["topic_name"].astype(str).fillna("").str.lower()

        # apply filtering
        if query:
            df = df[df["topic_name"].apply(lambda x: query in x)]

        # if nothing found
        if df.empty:
            return JsonResponse({
                "status": "success",
                "message": "No matching topics found",
                "top_topics": []
            })

        # sort results
        top_topics = (
            df.sort_values("growth_pct", ascending=False)
            .head(10)[required_cols]
            .to_dict(orient="records")
        )

        return JsonResponse({
            "status": "success",
            "message": "ML analysis completed",
            "query": query,
            "top_topics": top_topics
        })

    except Exception as e:
        return JsonResponse({
            "status": "error",
            "message": str(e)
        })