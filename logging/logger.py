import logging

logging.basicConfig(

filename="resume.log",

level=logging.INFO,

format="%(asctime)s %(message)s"

)

logger=logging.getLogger(__name__)