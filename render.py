import jinja2
import os
from model import Resume


def render_resume(data: Resume, template_folder: str = "templates", template_name: str = "resume_template.html", output_folder: str = "output") -> None:
    # Set up Jinja2 environment and load the template
    env = jinja2.Environment(loader=jinja2.FileSystemLoader(template_folder))
    template = env.get_template(template_name)
    rendered_resume = template.render(resume=data)
    
    # create output folder if it doesn't exist
    if not os.path.exists(output_folder):
            os.makedirs(output_folder)
    output_path = os.path.join(output_folder, "resume.html")
    
    # write the rendered resume to an HTML file
    with open(output_path, "w") as f:
        f.write(rendered_resume)

