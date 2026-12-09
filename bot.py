import logging
from telegram.ext import ApplicationBuilder

logging.basicConfig(level=logging.INFO)

app = ApplicationBuilder().token("9160906560:AAGNORKK0sew-3RF8QOMEraD40QZVKhkf_U").build()
app.run_polling()
