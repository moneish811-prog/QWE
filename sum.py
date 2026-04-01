import logging

logging.basicConfig(level=logging.INFO)


def sum(a,b):
    try:
        logging.info("Add %s and %s ",a,b)
        result= a+b
        logging.info("result %s",result)
        return result
    except Exception as e :
        logging.error("error %s",e)

sum(1,"hi")
