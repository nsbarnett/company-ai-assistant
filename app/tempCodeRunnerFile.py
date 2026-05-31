    app = FastAPI()
    api_key = os.getenv("OPENAI_API_KEY")

    Base.metadata.create_all(
        bind=engine
    )

    @app.get("/")
    def home():
        return {"message": "hello from docker"}