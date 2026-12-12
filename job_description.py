
# Predefined Skills for Different Job Roles

ROLE_SKILLS = {

    "python_developer": [
        "python",
        "sql",
        "flask",
        "django",
        "fastapi",
        "git",
        "github",
        "mysql",
        "problem solving"
    ],

    "java_developer": [
        "java",
        "sql",
        "mysql",
        "git",
        "github",
        "problem solving",
        "html",
        "css",
        "javascript"
    ],

    "data_analyst": [
        "python",
        "sql",
        "excel",
        "pandas",
        "numpy",
        "matplotlib",
        "data analysis",
        "power bi",
        "tableau"
    ],

    "machine_learning_engineer": [
        "python",
        "machine learning",
        "deep learning",
        "pandas",
        "numpy",
        "scikit-learn",
        "tensorflow",
        "pytorch",
        "data analysis",
        "git"
    ],

    "web_developer": [
        "html",
        "css",
        "javascript",
        "react",
        "angular",
        "node.js",
        "sql",
        "mysql",
        "mongodb",
        "git"
    ]

}


# Function to get required skills for selected job role
def get_role_skills(job_role):

    return ROLE_SKILLS.get(job_role, [])


# Run only when this file is executed directly
if __name__ == "__main__":

    for role, required_skills in ROLE_SKILLS.items():

        print("\nJob Role:", role)

        print("Required Skills:", required_skills)

        print("Total Required Skills:", len(required_skills))
