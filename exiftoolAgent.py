import openai
import subprocess
from config import OPENAI_API_KEY

client = openai.OpenAI(api_key=OPENAI_API_KEY)


def analyze_photo(photo_path, task):
    # use exiftool to extract metadata
    exiftool_command = f"exiftool {photo_path}"
    try:
        exiftool_output = subprocess.check_output(exiftool_command, shell=True, text=True)
    except subprocess.CalledProcessError:
        return "Error: Unable to extract metadata using exiftool."

    # use OpenAI to analyze the metadata based on the task
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are an AI assistant that analyzes photo metadata."},
            {"role": "user", "content": f"Based on the following metadata and the task '{task}', provide relevant information:\n\n{exiftool_output}"}
        ]
    )
    return response.choices[0].message.content



def main():
    
    print("Welcome, I am your AI assistant. I specialize in gathering metadata from photos.")
    user_choice = input("Would you like to provide a path to a photo for me to analyze? (yes/no): ")
    
    if user_choice.lower() == "no":
        print("Ok, let me know if you need any help in the future.")
        return
    elif user_choice.lower() == "yes":
        photo_path = input("Please provide the path to the photo: ")
        task = input("What would you like me to find metadata about? (title, description, tags): ")
        
        print("\nAnalyzing the photo...")
        answer = analyze_photo(photo_path, task)
        
        print("\nHere's the extracted metadata:")
        print(answer)
    
if __name__ == "__main__":
    main()

