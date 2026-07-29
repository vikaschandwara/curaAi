# from logger import logger

# def query_chain(chain,user_input:str):
#     try:
#         logger.debug(f"Running chain for input: {user_input}")
#         result=chain({"query":user_input})
#         response={
#             "response":result["result"],
#             "sources":[doc.metadata.get("sources","") for doc in result["source_documents"]]
#         }
#         logger.debug(f"Chain response:{response}")
#         return response
#     except Exception as e:
#         logger.exception("Error on query chain")
#         raise



















"""
=========================================================
            Retrieval Chain Query Utility
=========================================================

This module provides a helper function for executing the
RetrievalQA chain and formatting its response.

Responsibilities
----------------
1. Execute the LangChain RetrievalQA chain.
2. Extract the generated answer.
3. Collect source document information.
4. Log execution details for debugging.

NOTE:
This module does not perform document retrieval itself.
It simply executes an already configured RetrievalQA chain.
"""

from logger import logger


def query_chain(chain, user_input: str):
    """
    Execute the RetrievalQA chain for a user query.

    Parameters
    ----------
    chain
        Configured LangChain RetrievalQA chain.

    user_input : str
        User's question.

    Returns
    -------
    dict
        Dictionary containing:
        - response : Generated answer.
        - sources  : List of source document paths.
    """

    try:
        # Log the incoming user query for debugging.
        logger.debug(f"Running RetrievalQA chain for input: {user_input}")

        # Execute the RetrievalQA chain.
        result = chain({"query": user_input})

        # Format the response returned to the API layer.
        response = {
            "response": result["result"],
            "sources": [
                doc.metadata.get("sources", "")
                for doc in result["source_documents"]
            ],
        }

        logger.debug(f"Chain response: {response}")

        return response

    except Exception as exc:
        # Log the complete exception traceback.
        logger.exception("Error while executing RetrievalQA chain.")

        # Re-raise the original exception so it can be handled
        # by the global exception middleware.
        raise