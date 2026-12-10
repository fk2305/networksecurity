from networksecurity.components.data_validation import DataValidation

from networksecurity.components.data_ingestion import DataIngestion
from networksecurity.components.data_transformation import DataTransformation
from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging
from networksecurity.entity.config_entity import DataIngestionConfig, TrainingPipelineConfig, DataValidationConfig,DataTransformationConfig
import sys

if __name__=='__main__':
    try:
        trainingPipelineConfig = TrainingPipelineConfig()
        dataIngestionConfig = DataIngestionConfig(trainingPipelineConfig)
        dataValidationConfig = DataValidationConfig(trainingPipelineConfig)

        data_ingestion = DataIngestion(dataIngestionConfig)
        logging.info("Initiate the data ingestion")
        dataingestionartifact=data_ingestion.initiate_data_ingestion()
        print(dataingestionartifact)
        logging.info("Data Ingestion Completed")
        data_validation=DataValidation(dataingestionartifact, dataValidationConfig)
        logging.info("Initiate the data Validation")
        dataValidationArtifact=data_validation.initiate_data_validation()
        print(dataValidationArtifact)
        logging.info("Data Validation Completed")
        logging.info("Initiate Data Transformation")
        data_transformation_config = DataTransformationConfig(trainingPipelineConfig)
        data_transformation= DataTransformation(dataValidationArtifact, data_transformation_config)
        dataTransformationArtifact=data_transformation.initiate_data_transformation()
        print(dataTransformationArtifact)
        logging.info("Data Transformation Completed")

    except Exception as e:
        raise NetworkSecurityException(e,sys)