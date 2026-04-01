# Scottish Connectivity & Deployment Priority Engine 🏴󠁧󠁢󠁳󠁣󠁴󠁿

## 📖 The Story Behind the Project
In the push to connect Scotland’s most remote communities, infrastructure providers face a constant logistical challenge: **identifying which underserved areas should be prioritized for deployment.** It isn't enough to just find a gap in coverage; that gap must be within a technically viable distance of an existing network hub to be financially sustainable.

I built this project to bridge that gap between raw geographic data and actionable business intelligence. I started by engineering a simulation suite to generate 500+ realistic Scottish coordinate points, ranging from the dense Central Belt to the sparse Highlands. 

The core of the solution is a **FastAPI-powered geospatial engine**. Instead of simple linear math, I implemented the **Haversine formula** to account for the Earth's curvature—essential for accurate planning across Scotland's rugged terrain. I then developed a tiered priority algorithm that categorizes sites based on "Serviceable Gaps." This ensures that "Expansion Zones" (2–25 miles from a hub) are flagged as critical, while sites that are too close (already covered) or too far (logistically unfeasible) are deprioritized.

The result is a high-precision tool that allows planners to move from "where are the people?" to "where can we actually build today?"

## 🛠️ Tech Stack
* **Backend:** Python (FastAPI)
* **Data Science:** Pandas, NumPy
* **Validation:** Pydantic (Strict Coordinate Constraints)
* **Logic:** Spherical Trigonometry (Haversine Formula)

---

## 🚀 How to Run This Project (Step-by-Step)
*This guide is designed for anyone to follow, even with zero coding experience.*

### 1. Initial Setup
1. **Download the Code:** Click the green **"Code"** button at the top of this GitHub page and select **"Download ZIP"**. Extract this folder to your Desktop.
2. **Install Python:** If you don't have it, download it from [python.org](https://www.python.org/downloads/). (**Crucial:** Check the box that says **"Add Python to PATH"** during installation).

### 2. Opening the Project
1. Open your computer's **Terminal** (Type `cmd` in the Windows search bar OR open **Terminal** on Mac).
2. Type `cd` followed by a space, then drag your project folder from the Desktop into the terminal window. Hit **Enter**.
   * *Example: `cd C:\Users\YourName\Desktop\scotland-project`*

### 3. One-Time Setup (Environment & Dependencies)
Copy and paste the line for your operating system and hit **Enter**:

* **Windows:**
    ```bash
    python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt
    ```
* **Mac / Linux:**
    ```bash
    python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
    ```

### 4. Running the Engine
Now, start the "brain" of the project by typing this and hitting **Enter**:
```bash
uvicorn app.main:app --reload

You will see a message saying Uvicorn running on http://127.0.0.1:8000. Keep this window open while testing!

🧪 Live Testing: Challenge the Logic
You can verify the accuracy of this engine by comparing it against real-world locations on Google Maps.

Step 1: Get Coordinates from Google Maps
Go to Google Maps.

Right-click any location (e.g., Edinburgh Castle).

The first line in the menu is the coordinates (e.g., 55.9486, -3.1999). Click them to copy.

Repeat this for a second location (e.g., Glasgow Cathedral).

Step 2: Use the API
Open your web browser to: http://127.0.0.1:8000/docs

Click the green POST /calculate-priority box, then click "Try it out".

Replace the numbers in the text box with your Google Maps coordinates:

lat = Latitude (the first number)

lon = Longitude (the second number)

Click the big blue "Execute" button.

Step 3: Check the Results
Scroll down to the "Response body". The engine will return:

distance_miles: The high-precision distance.

priority_score: A value out of 100 based on deployment viability.

status: A human-readable assessment (e.g., "Critical Priority" vs "Out of Range").