import logging
import os

#crear logger para crear el seguimiento
os.makedirs("logs",exist_ok=True)

logging.basicConfig(
    filename="logs/execution.log",
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(name)s - %(message)s',
    force=True
)
logger = logging.getLogger(__name__)

