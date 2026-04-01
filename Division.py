import logging

logging.basicConfig(level=logging.INFO)


def sub(a,b):
    try:
        logging.info("Division %s and %s ",a,b)
        result= a/b
        logging.info("result %s",result)
        return result
    except Exception as e :
        logging.error("error %s",e)

sum(1,"hi")
