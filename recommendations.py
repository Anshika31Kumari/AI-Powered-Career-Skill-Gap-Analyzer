
# Learning Recommendations System

recommendations = {

    # Programming Languages
    "python": "Learn Python basics, variables, functions, OOP, exception handling and practical coding.",

    "java": "Learn Java fundamentals, OOP concepts, collections, exception handling and JDBC.",

    "javascript": "Learn JavaScript fundamentals, DOM manipulation, ES6 features and asynchronous programming.",

    # Database Skills
    "sql": "Learn SQL queries, joins, subqueries, aggregate functions and database management.",

    "mysql": "Learn MySQL database design, CRUD operations, joins, indexing and query optimization.",

    "mongodb": "Learn MongoDB collections, documents, CRUD operations and database queries.",

    # Python Frameworks
    "flask": "Learn Flask framework, routing, templates, REST APIs and build web applications.",

    "django": "Learn Django framework, models, views, templates, ORM and Django REST Framework.",

    "fastapi": "Learn FastAPI, API development, request validation, Pydantic and REST APIs.",

    # Data Analysis
    "pandas": "Learn data manipulation, data cleaning, filtering and analysis using Pandas.",

    "numpy": "Learn NumPy arrays, indexing, mathematical operations and numerical computing.",

    "matplotlib": "Learn data visualization using Matplotlib, including line charts, bar charts and histograms.",

    "excel": "Learn Excel formulas, functions, pivot tables, charts and data analysis.",

    "power bi": "Learn Power BI, data transformation, DAX, dashboards and interactive reports.",

    "tableau": "Learn Tableau, data visualization, interactive dashboards and data storytelling.",

    "data analysis": "Learn data cleaning, exploratory data analysis, visualization and statistical analysis.",

    "data science": "Learn statistics, Python, data preprocessing, visualization and machine learning fundamentals.",

    # Machine Learning and AI
    "machine learning": "Study supervised and unsupervised learning, ML algorithms, model training and evaluation.",

    "deep learning": "Study neural networks, CNNs, RNNs and deep learning model development.",

    "artificial intelligence": "Learn AI fundamentals, intelligent systems, search algorithms and machine learning.",

    "natural language processing": "Learn text preprocessing, tokenization, NLP techniques and language models.",

    "scikit-learn": "Learn Scikit-learn for data preprocessing, model training, classification and model evaluation.",

    "tensorflow": "Learn TensorFlow, neural networks, model building and deep learning applications.",

    "pytorch": "Learn PyTorch tensors, neural networks, model training and deep learning workflows.",

    # Web Development
    "html": "Learn HTML structure, semantic elements, forms and web page creation.",

    "css": "Learn CSS styling, layouts, Flexbox, Grid and responsive web design.",

    "react": "Learn React components, props, state, hooks and frontend application development.",

    "angular": "Learn Angular components, services, routing and TypeScript fundamentals.",

    "node.js": "Learn Node.js, server-side JavaScript, Express.js and REST API development.",

    # Version Control and Cloud
    "git": "Learn Git commands, branching, merging and version control.",

    "github": "Learn GitHub repositories, commits, pull requests, issues and collaboration.",

    "docker": "Learn Docker containers, images, Dockerfiles and application deployment.",

    "aws": "Learn AWS fundamentals, EC2, S3, IAM and cloud deployment.",

    "azure": "Learn Microsoft Azure fundamentals, cloud services and application deployment.",

    # Programming Concepts and Soft Skills
    "problem solving": "Practice coding problems, logical reasoning, data structures and algorithms.",

    "communication": "Improve verbal and written communication, presentation and teamwork skills.",

    "leadership": "Develop leadership, teamwork, decision-making and project management skills.",

    # Other
    "c++": "Learn C++ fundamentals, OOP, pointers, data structures and algorithms.",

    "c#": "Learn C# fundamentals, OOP, .NET and application development."

}


# Function to generate recommendations

def generate_recommendations(missing_skills):

    suggested_learning = {}

    for skill in missing_skills:

        suggestion = recommendations.get(
            skill.lower(),
            "Explore learning resources for this skill."
        )

        suggested_learning[skill] = suggestion

    return suggested_learning
