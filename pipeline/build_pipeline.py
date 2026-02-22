from src.vectorstore import VectorStoreBuilder
from src.data_loader import AnimeDataLoader
from utils.logger import get_logger
from utils.custom_exception import CustomException
from dotenv import load_dotenv


load_dotenv()

logger = get_logger(__name__)


def main():
    
    try:
        
        logger.info("Starting to build pipeline...")

        loader = AnimeDataLoader(original_csv="data/anime_with_synopsis.csv", processed_csv="data/anime_processed.csv")
        processed_csv = loader.load_and_process()

        logger.info("Data loaded and processed.")

        vector_builder = VectorStoreBuilder(processed_csv)
        vector_builder.build_and_save_vectorstore()

        logger.info("Vector Store created successfully.")
        logger.info("Pipeline built successfully.")
        



    except Exception as e:

        logger.error(f"Failed to execute the pipeline...\n{str(e)}")
        raise CustomException("Error during building the pipeline.", e)
    


if __name__ == "__main__":

    main()
