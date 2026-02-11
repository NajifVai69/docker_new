# backend/main.py
import dotenv

def main():
    # Dummy use of dotenv just to check requirement is loaded
    dotenv.load_dotenv()
    # a = input("Enter something for backend: ")
    with open("/app/frontend/output_b.txt", "w") as f:
        f.write("Hi Najif from frontend\n")
        # f.write(f"You entered: {a}\n")
    print("Hi Najif from frontend")


if __name__ == "__main__":
    main()
