from app import app
import uvicorn

def main():
    uvicorn.run(app="main:app", host = "127.0.0.1", reload = True)

if __name__ == "__main__":
    main()
    
    
def new():
    pass