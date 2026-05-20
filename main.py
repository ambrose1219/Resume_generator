from reader import read_data                              
from ai_agent import generate_resume_json                                   
from parser import parse_response           
from render import render_resume 
import ollama
import sys

def main():
    try:
        if len(sys.argv) == 2:
            # Set up model name and folder paths
            ollama_model_name = sys.argv[1]
            source_folder = "sources"
            template_folder = "templates"
            output_folder = "output"

            # Print formatting
            strat_greet = f"Starting resume generation process..."
            model_sign = f"( Model: {sys.argv[1]} )"
            final_greet = f"Resume generated successfully and saved to {output_folder}/resume.html"
            box_width = max(len(strat_greet + " " + model_sign), len(final_greet)) + 4
            print('\n' + '-' * box_width)
            if len(strat_greet + " " + model_sign) < box_width:
                print(" " * 2 + strat_greet + " " * (box_width - len(strat_greet) - len(model_sign) - 4) + model_sign +  " " * 2 + "\n")
            else: 
                print(" " * 2 + strat_greet + " " + model_sign + " " * 2 + "\n")

            # Read the source content
            source_content = read_data(source_folder)

            # Interact with ollama
            ollama_response = generate_resume_json(source_content, ollama_model_name, box_width)

            # Parse the response and build the Resume object
            extracted_json = parse_response(ollama_response)

            # Render the resume using Jinja2 template
            render_resume(extracted_json, template_folder = template_folder, output_folder = output_folder)

            print("\n\n" + " " * 2 +final_greet)
            print('-' * box_width + '\n')
        else:
            print("Usage: python3 main.py <ollama_model_name>")
            sys.exit(1)
    except ollama.ResponseError as e:
        print(f"Ollama model {ollama_model_name} not found. Please check the model name and try again.")
        sys.exit(1) 


if __name__ == "__main__":
    main()