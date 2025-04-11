![Project Status](https://img.shields.io/badge/Status-In%20Progress-yellow?style=for-the-badge)

![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=postgresql&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![Google GenAI](https://img.shields.io/badge/Google%20GenAI-4285F4?style=for-the-badge&logo=google&logoColor=white)

# Social Media Trend Aggregator and Insights Tool
The application will be a full stack application, which will provide business owners and the advertisers with innovative tools to study, analyse and interpret behaviour and trends occurring in real time on social networks. Using the analytics powered by AI, users will be able to learn about the audience, their interests, engagements, and discussions taking place on various platforms. This will help businesses create better advertising campaigns, improve their targeting, and stay ahead of the competition in our more digital world.

The system will be able to scrape trending content from at least two major social media platforms on a daily and weekly basis. The application will be able to use a large language model (LLM) to categorise and summarise key trend analysis. We will show this through a clean UI, offering features such as trend visualisation. This project aims to enhance data-driven decision making for businesses, harnessing the potential of artificial intelligence-powered automation in order to optimise marketing efforts for maximum engagement.

## Features
- 📊 **Trend Analysis**: Real-time analysis of social media trends.
- 🧠 **AI-Powered Insights**: Leverage AI to gain deep insights into audience behavior.
- 📈 **Trend Visualization**: Visual representation of trending topics.
- 🔍 **Sentiment Analysis**: Understand the sentiment behind social media posts.
- 🗂️ **Categorization**: Automatic categorization of trends using LLM.
- 📅 **Daily & Weekly Reports**: Regular updates on trending content.
- 🌐 **Multi-Platform Support**: Scrape data from multiple social media platforms.
- 🖥️ **User-Friendly Interface**: Clean and intuitive UI for easy navigation.
- 🚀 **Optimized Marketing**: Enhance marketing strategies with data-driven decisions.
- 🔄 **Continuous Updates**: Stay ahead with the latest trends and insights.

# Background
Integral Ad Science (IAS) are a world leader in digital media quality who provide market-leading solutions that ensure ads are viewable by real people, in safe environments, and relevant contexts. IAS which started in 2009 uses advanced techniques such as artificial intelligence and machine learning, to help brands optimise their ad campaigns, maximise return on investment, and maintain trust with their audiences.  The goal of IAS is to create a more transparent and efficient digital advertising environment. IAS are a trusted partner that supports advertisers, publishers and platforms across all markets and industries to empower them to take data-driven decisions and stay ahead in ever-changing digital realms.

This project includes building an AI social media trend aggregator that interprets trending videos and texts while giving an analysis on the content, such as the main factors that contributed to making it trending. This system is built using VLLMs that aid in automatic detection of new trends along with sentiment detection, thus providing accurate contextual information and real time observation. Many businesses will often struggle with keeping up to date with the latest trends, thus missing out on opportunities and using ineffective marketing strategies. This tool can help fix some of those issues, ensuring that companies remain competitive in an ever-evolving landscape.

# The Team
Our team is made up of a mix of second and third-year students studying computer science at Trinity College Dublin. The third-year students were in charge of project management, while second-year students focused on development. 
## The Team

### The 3rd Years
- [**Taufiq Kazi**](https://gitlab.scss.tcd.ie/kazit) - *Team Co-Lead*
- [**Naum David Rosca**](https://gitlab.scss.tcd.ie/roscan) - *Team Co-Lead*
- [**Bianca Ivascu**](https://gitlab.scss.tcd.ie/ivascub) - *Frontend Lead*
- [**Jason Qu**](https://gitlab.scss.tcd.ie/quja) - *Backend Lead*

### The 2nd Years
- [**Nandana Arun**](https://gitlab.scss.tcd.ie/arunn) - *Frontend/Backend Developer*
- [**Conor Hobbs**](https://gitlab.scss.tcd.ie/hobbsco) - *Frontend/Backend Developer*
- [**Riccardo Riggi**](https://github.com/riccardoriggi) - *Data Scraping Developer*
- [**Mark Varghese**](https://gitlab.scss.tcd.ie/mvarghes) - *AI Developer*

## The Mentors
Special thanks to our clients from Integral Ad Science: Paulo da Costa, David Monaghan and Ravi Yadav, along with our demonstrator Fiona Murphy for their help and guidance. 

# Find Out More
You can also follow our social media pages:

[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/sweng__20/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/company/tcd-scss-sweng/posts/?feedView=all)

# Getting Started
## Pre-Requirements

Before running the project, ensure the following setup steps are completed. All necessary credentials should be stored in a `.env` file located at the root of your project.

### 1. Obtain Gemini API Key
- Go to [Gemini](https://aistudio.google.com/) and sign in or create an account.
- Navigate to your account settings and generate an API key.
- Add the key to your `.env` file as follows:
   ```
   GEMINI_API_KEY = your_gemini_api_key
  ```
### 2. Obtain RapidAPI Keys
- Visit [RapidAPI](https://rapidapi.com/) and create an account if you don’t already have one.
- Subscribe to the APIs listed below in marketplace.
   - [YoutubeAPI](https://rapidapi.com/Glavier/api/youtube138/pricing)
      - Tier required for application to run: PRO
   - [TwitterAPI](https://rapidapi.com/omarmhaimdat/api/twitter-v24/pricing)
      - Tier required for application to run: PRO
   - [TikTokAPI](https://rapidapi.com/congco88/api/tiktok-private1)
      - Tier required for application to run: PRO
- Find your API key in **My Apps > Security**.
- Add the key to your `.env` file as below
```
PLATFORMNAME_API_KEY = platform_api_key 
```
### 3. Set Up MySQL Database
- Install MySQL or use an online database such as google cloud and create a new database.
- Construct your database URL in the following format:
```
mysql+pymysql://username:password@localhost:3306/database_name
```
> **Note:** Do not commit your `.env` file to version control. Add it to your `.gitignore` to keep your credentials secure.
# Manual Setup
## Running the Backend
1. **📥 Clone the repository**:
    ```sh
    git clone https://gitlab.scss.tcd.ie/kazit/sweng25_group20_socialmediatrendaggregatorandinsightstool.git
    cd sweng25_group20_socialmediatrendaggregatorandinsightstool
    ```

2. **🐍 Set up the virtual environment**:
    ```sh
    python -m venv venv
    .\venv\bin\activate.ps1  # On Mac use `source venv/bin/activate`
    ```

3. **📦 Install the dependencies**:
    ```sh
    pip install -r requirements.txt
    ```

4. **🚀 Run the backend server**:
    ```sh
    uvicorn server:app --reload
    ```


## Running the Frontend
1. **💻 Run the frontend**:
In order to run the frontend for the first time you need 'Node.js' and 'npm' installed
If you don't have these tools installed yet, you can download them from the official websites:
- [Download Node.js](https://nodejs.org/)
- [Install npm](https://docs.npmjs.com/downloading-and-installing-node-js-and-npm)

2. **📂 Navigate to the frontend directory and install dependencies**:
    ```sh
    cd frontend
    npm install
    ```
    ```sh
    npm run dev
    ```

# Running with Docker
1. **🐳 Build the Docker images**:
    ```sh
    docker-compose build
    ```

2. **▶️ Run the containers**:
    ```sh
    docker-compose up
    ```

3. **🌐 Access the application**:
    - Backend: `http://localhost:8000`
    - Frontend: `http://localhost:3000`

4. **🛑 Stopping the containers**:
    ```sh
    docker-compose down
    ```

# Docker
### Building and running your application

When you're ready, start your application by running:
`docker compose up --build`.

Your application will be available at http://localhost:5173.

### Deploying your application to the cloud

First, build your image, e.g.: `docker build -t myapp .`.
If your cloud uses a different CPU architecture than your development
machine (e.g., you are on a Mac M1 and your cloud provider is amd64),
you'll want to build the image for that platform, e.g.:
`docker build --platform=linux/amd64 -t myapp .`.

Then, push it to your registry, e.g. `docker push myregistry.com/myapp`.

Consult Docker's [getting started](https://docs.docker.com/go/get-started-sharing/)
docs for more detail on building and pushing.

### References
* [Docker's Node.js guide](https://docs.docker.com/language/nodejs/)
# Testing
## Backend
### Analyse User Prompt
To call the `/analyse_user_prompt/` endpoint, you can use tools like `curl`, Postman, or even write a simple Python script using the `requests` library. Here are examples for each method:

### Using `curl`
```sh
curl -X POST "http://127.0.0.1:8000/analyse_user_prompt/" -H "Content-Type: application/json" -d "{\"prompt\": \"Your prompt here\"}"
```

### Using Postman
1. Open Postman.
2. Set the request type to `POST`.
3. Enter the URL: `http://127.0.0.1:8000/analyse_user_prompt/`.
4. Go to the `Body` tab and select `raw`.
5. Set the format to `JSON`.
6. Enter the JSON payload:
   ```json
   {
       "prompt": "Your prompt here"
   }
   ```
7. Click `Send`.

### Using a Python Script
```python
import requests

url = "http://127.0.0.1:8000/analyse_user_prompt/"
payload = {
    "prompt": "Your prompt here"
}
headers = {
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)

if response.status_code == 200:
    print("Analysis:", response.json())
else:
    print("Error:", response.status_code, response.text)
```

### Running the FastAPI Server
Make sure your FastAPI server is running. You can start it with the following command:
```sh
uvicorn server:app --reload
```

Replace `"Your prompt here"` with the actual prompt you want to analyze. This will send a POST request to the `/analyse_user_prompt/` endpoint and print the response.