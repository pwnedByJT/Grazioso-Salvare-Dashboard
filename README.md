# Grazioso Salvare Animal Rescue Dashboard
**CS 340 Project Two**  
**Student:** Justin Turner  
**Date:** December 2025

## Project Overview
The purpose of this project was to design and develop a client-facing dashboard for Grazioso Salvare, an international animal rescue training organization. The dashboard allows users to interact with data from the Austin Animal Center Outcomes dataset to identify dogs that may be suitable for different types of search-and-rescue training.

This application connects a MongoDB database to a Python-based web dashboard built using the Dash framework. Users can filter available dogs by rescue type and immediately see updated results in a data table, a geolocation map, and a breed distribution chart.

## Required Functionality
* **Interactive Filter Options:** Water Rescue, Mountain/Wilderness Rescue, Disaster/Individual Tracking, Reset
* **Interactive Data Table:** Updates dynamically based on the selected filter
* **Geolocation Map:** Displays the location of the filtered animals
* **Breed Distribution Chart:** Visualizes the data based on the current selection

## Dashboard Execution & Screenshots

### 1. Dashboard Starting State (Unfiltered)
*Description: Shows the dashboard in its initial state with all widgets visible and the reset filter applied.*

![Dashboard Starting State](screenshots/dashboard_reset.png)

### 2. Water Rescue Filter Applied
*Description: Shows the dashboard filtering for Water Rescue breeds (e.g., Labradors, Newfoundlands).*

![Water Rescue Filter](screenshots/water_rescue.png)

### 3. Mountain or Wilderness Rescue Filter Applied
*Description: Shows the dashboard filtering for Mountain Rescue breeds (e.g., German Shepherds, Malamutes).*

![Mountain Rescue Filter](screenshots/mountain_rescue.png)

### 4. Disaster or Individual Tracking Filter Applied
*Description: Shows the dashboard filtering for Disaster Tracking breeds (e.g., Bloodhounds, Shepherds).*

![Disaster Tracking Filter](screenshots/disaster_tracking.png)

### 5. Grazioso Salvare Logo
*Description: Company logo displayed in the dashboard header.*

![Logo](screenshots/logo.png)

## Installation and Usage

### Prerequisites
* Python 3.x
* MongoDB running on localhost:27017
* Austin Animal Center database imported as `aac` database

### Installation Steps
1. **Install Required Python Packages:**
   ```bash
   pip install dash pandas plotly pymongo dash-leaflet jupyter-dash
   ```

2. **Database Setup:**
   Ensure MongoDB is running and the `aac` database with `animals` collection is properly imported.

3. **Authentication:**
   The application uses the following default credentials:
   - Username: `aacuser`
   - Password: `SNHU1234`

4. **Run the Application:**
   Open `ProjectTwoDashboard.ipynb` in Jupyter Notebook and execute all cells sequentially.

## Project Structure
```
├── CRUD_Python_Module.py          # Database CRUD operations (Model)
├── ProjectTwoDashboard.ipynb      # Dashboard application (View & Controller)
├── CS_340_Project_Two_Justin_Turner.docx  # Project documentation
├── README.md                      # This file
├── Grazioso Salvare Logo.png      # Company logo
└── screenshots/                   # Dashboard screenshots
    ├── dashboard_reset.png
    ├── water_rescue.png
    ├── mountain_rescue.png
    ├── disaster_tracking.png
    └── logo.png
```

## Tools Used and Rationale

### Python
Selected for its strong data processing capabilities and extensive library ecosystem for web development and data visualization.

### MongoDB
Selected for its flexible, document-based storage model which perfectly fits the semi-structured JSON-like animal dataset. MongoDB allows for easy schema modifications if the data structure changes in the future.

### Dash Framework
Selected to implement the Model-View-Controller (MVC) pattern directly in Python, eliminating the need for separate HTML/JavaScript development:
* **Model:** MongoDB database accessed via `CRUD_Python_Module.py`
* **View:** Dash HTML and Core Components for user interface
* **Controller:** Python callback functions handling user interactions

### Plotly & Dash Leaflet
Used for interactive data visualization (pie charts) and geospatial mapping capabilities.

## Challenges and Solutions

### Challenge 1: Complex MongoDB Queries
**Problem:** Constructing MongoDB queries to filter by both specific breed lists and age requirements simultaneously was initially error-prone.

**Solution:** Implemented a `_build_query()` helper method in the DashboardController class that dynamically constructs dictionary-based queries. This separation of concerns made the code more modular, testable, and easier to debug.

### Challenge 2: Widget Synchronization
**Problem:** Ensuring the data table, map, and pie chart all updated simultaneously without displaying mismatched data.

**Solution:** Structured Dash callbacks to share the same input triggers and linked visualizations to the table's `derived_virtual_data`, ensuring all components reflect exactly what the user sees.

---

## Reflection

### How do you write programs that are maintainable, readable, and adaptable?

Writing maintainable code requires careful attention to structure, documentation, and separation of concerns. In this project, I demonstrated these principles through the CRUD Python module from Project One. The `AnimalShelter` class encapsulates all database operations behind a clean, simple interface with methods like `create()`, `read()`, `update()`, and `delete()`. This modular design meant that the dashboard code in Project Two never had to know the details of MongoDB connection strings, authentication, or query syntax—it simply called `db.read(query)` and received results.

The advantages of working this way are substantial. First, the CRUD module is reusable across multiple projects. If Grazioso Salvare needs a different dashboard or a mobile app in the future, the same CRUD module can be imported and used immediately. Second, maintenance becomes much easier. If we need to change database servers, update authentication, or switch from MongoDB to a different database entirely, we only need to modify the CRUD module—the dashboard code remains unchanged. Third, the code is more testable because each component can be tested independently.

Looking forward, this CRUD module could be extended to support other animal shelter organizations, adapted for different types of datasets (like veterinary records or adoption histories), or even generalized into a template for building CRUD modules for any MongoDB database. The key is that by investing time upfront to build a well-documented, modular component, I've created a tool that will save time and reduce errors in future projects.

### How do you approach a problem as a computer scientist?

When I approached the Grazioso Salvare project, I started by thoroughly analyzing the client requirements to understand not just what they wanted, but why they wanted it. Grazioso Salvare needed to quickly identify suitable rescue dogs from a large dataset, so I knew the solution needed to be fast, visual, and intuitive for non-technical users.

My approach differed from previous assignments in several important ways. In earlier courses, I often worked with predetermined data structures and clear specifications. This project required me to analyze a real-world dataset, identify patterns in the data (like which breeds appear most frequently), and then design queries that matched the client's complex requirements. I had to think about the user experience—how would a rescue coordinator actually use this tool in their daily work?

The techniques I used included breaking the problem into layers (database, business logic, presentation), prototyping the dashboard incrementally, and testing each filter type thoroughly with real data. I also learned the value of building helper methods like `_build_query()` to handle complexity behind clean interfaces.

For future database projects, I would continue using this layered approach and would add more emphasis on documentation from the start. I would also consider scalability earlier in the design process—asking questions like "What if this dataset grows to millions of records?" or "What if the client needs to add new rescue types?" Building flexible, well-documented systems from the beginning makes it much easier to adapt to changing requirements.

### What do computer scientists do, and why does it matter?

Computer scientists solve problems by creating tools and systems that help people work more efficiently and make better decisions. In the case of this project, I transformed a large, unwieldy spreadsheet of animal data into an interactive tool that lets Grazioso Salvare staff identify suitable rescue dogs in seconds instead of hours.

This work matters because it has real-world impact. Before having this dashboard, a rescue coordinator might have spent hours manually filtering through spreadsheets, risking errors and missing potential candidates. Now, they can select "Water Rescue," see exactly which dogs match their criteria, view their locations on a map, and understand the breed distribution—all in a visual, intuitive interface. This means more dogs can be evaluated for training programs, rescue operations can be staffed more quickly, and ultimately, more lives can be saved in emergency situations.

The broader significance is that computer scientists act as translators between human needs and technological solutions. We take complex problems, break them down into manageable components, and build systems that make difficult tasks easier. Whether it's helping a rescue organization find suitable dogs, enabling doctors to analyze medical data more quickly, or helping businesses understand their customers better, the work of computer scientists directly improves how people accomplish their goals. In Grazioso Salvare's case, our work doesn't just make their job easier—it helps them save lives more effectively.

---

## Contact
**Justin Turner**  
CS 340 - Client/Server Development  
Southern New Hampshire University

## License
This project was completed as part of academic coursework for Southern New Hampshire University.