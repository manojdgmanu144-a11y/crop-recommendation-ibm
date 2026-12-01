# Crop Recommendation (IBM watsonx.ai)

AutoAI Snap Random Forest Classifier deployed on IBM Cloud Pak for Data.
`predict.py` calls the deployed endpoint and returns the recommended crop.

## Run
pip install -r requirements.txt
Set IBM_API_KEY and IBM_DEPLOYMENT_URL as environment variables, then:
python predict.py