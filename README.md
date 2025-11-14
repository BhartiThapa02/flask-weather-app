# 🌦️ Modern Flask Weather App

A beautifully designed, responsive weather web application built with **Flask (Python)** and the **WeatherStack API**.  
It dynamically updates the background GIF based on real-time weather conditions — giving a clean, animated, and modern look.

---

## ⚡ Features

✅ Real-time weather updates using **WeatherStack API**  
✅ Dynamic background GIFs based on weather conditions (sunny, rainy, cloudy, etc.)  
✅ **Modern glassmorphism UI** built with TailwindCSS  
✅ Clean and responsive design for all screen sizes  
✅ API key securely managed with `.env` file  
✅ Simple and well-structured Flask backend  

---

## 🧱 Tech Stack

| Layer      | Technology |
|-------------|-------------|
| **Frontend** | HTML5, TailwindCSS, JavaScript |
| **Backend**  | Flask (Python) |
| **API**      | WeatherStack |
| **Environment** | python-dotenv |
| **Data Handling** | JSON |

---

## 🎥 Live Demo / Preview

[![Live Demo Thumbnail](static/preview/preview.png)](static/preview/weather_forecast_demo_video.mp4)

Click the image to watch the video.

---

## 🛠️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/flask-weather-app.git
cd flask-weather-app
2️⃣ Create and Activate a Virtual Environment
bash
Copy code
python -m venv venv
On Windows:

bash
Copy code
venv\Scripts\activate
On macOS/Linux:

bash
Copy code
source venv/bin/activate
3️⃣ Install Dependencies
bash
Copy code
pip install flask python-dotenv requests
Optionally, save them:

bash
Copy code
pip freeze > requirements.txt
4️⃣ Add Your API Key
Create a .env file in your project root and add:

ini
Copy code
WEATHERSTACK_API_KEY=your_actual_api_key_here
Get your free API key from https://weatherstack.com

5️⃣ Run the Flask App
bash
Copy code
python app.py
Then open your browser and visit:
👉 http://127.0.0.1:5000

🌈 How It Works
1️⃣ User enters a city name in the search bar.
2️⃣ Flask sends a request to the WeatherStack API to fetch live data.
3️⃣ The background GIF changes based on the current weather (clear, cloudy, rainy, etc.).
4️⃣ The app displays temperature, humidity, pressure, and condition dynamically.

🧠 JSON-Driven Weather Mapping
Weather conditions are mapped in weather_gifs.json:

json
Copy code
{
  "sunny": ["sunny", "clear", "bright", "hot"],
  "cloudy": ["cloudy", "overcast", "partly cloudy", "mostly cloudy"],
  "rainy": ["rain", "drizzle", "showers", "light rain", "heavy rain", "rainstorm"],
  "thunder": ["thunder", "thunderstorm", "lightning", "storm", "tornado"],
  "snowy": ["snow", "sleet", "hail", "blizzard", "ice"],
  "fog": ["fog", "mist", "haze", "smoke", "smog"],
  "windy": ["wind", "breezy", "gust", "windy"]
}

This allows you to add or modify weather conditions easily without editing Python code.

💡 Customization Tips
✨ Replace GIFs in /static/gifs/ with your own high-quality transparent animations.
🎨 Modify Tailwind classes in index.html to tweak UI transparency, typography, or colors.
🌐 Deploy easily to Render, Railway, or PythonAnywhere for free hosting.

🧰 Example Environment
Component	Version
Python	3.11+
Flask	3.0.3
WeatherStack API	Free Tier
TailwindCSS	CDN Version

🚀 Deployment (Optional)
Deploy on Render
Push your project to GitHub.

Go to Render.com.
Create a new Web Service, connect your GitHub repo.

Add your environment variable:
ini
Copy code
WEATHERSTACK_API_KEY=your_api_key_here
Deploy 🚀

👨‍💻 Author
Bharti Thapa
📧 Contact: bhartithapa6538@gmail.com

🏷️ GitHub Tags
flask weather weatherstack api python tailwindcss webapp responsive-ui flask-app weather-app portfolio

📜 License
This project is open-source and available under the MIT License.

⭐ If you like this project, please star the repo on GitHub!

