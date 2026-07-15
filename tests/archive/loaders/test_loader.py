from app.application.ingestion.manager import LoaderManager



manager = LoaderManager()
loader = manager.get_loader("samples/logs/pod.log")

documents = loader.load("samples\\logs\\pod.log")

print(documents)