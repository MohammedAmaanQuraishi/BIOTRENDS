from celery import shared_task
from apps.ml.pipeline import PubMedPipeline

@shared_task
def run_pipeline_task(file_path):

    pipeline = PubMedPipeline()
    result = pipeline.run(file_path)

    return result