import uvicorn

def run():
    uvicorn.run(
        "app.setup.setup:setup_app",
        host="0.0.0.0",
        port=8080,
        reload=True,
        factory=True,
    )

if __name__ == "__main__":
    run()
