from kfp import dsl
from kfp.dsl import component


@component(
    base_image="python:3.9",
    packages_to_install=["pandas", "scikit-learn"]
)
def data_processing():
    print("Procesando datos...")


@component(
    base_image="aaronsanchezbelber/my-cancer-app:latest"
)
def model_training():
    print("Entrenando modelo...")


@dsl.pipeline(
    name="cancer-mlops-pipeline",
    description="Pipeline MLOps Cancer"
)
def mlops_pipeline():
    dp = data_processing()
    mt = model_training()
    mt.after(dp)


if __name__ == "__main__":
    from kfp import compiler
    compiler.Compiler().compile(
        pipeline_func=mlops_pipeline,
        package_path="mlops_pipeline.yaml"
    )
