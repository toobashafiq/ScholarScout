# ScholarScout – Scholarship Finder System

## Project Title

**ScholarScout – Scholarship Finder System**

---

## Objective

ScholarScout is a Python-based desktop application that automatically searches and collects scholarship opportunities from scholarship websites. The system extracts scholarship details such as **scholarship name, country, deadline, eligibility, and application link**, stores the data in a CSV file, and displays it through a user-friendly Tkinter graphical interface.

The objective of this project is to help students quickly find scholarship opportunities without manually browsing multiple websites.

---

## Installation Steps

### 1. Install Python

Install **Python 3.10** or later.

### 2. Download the Project

Download the project files and extract them into a folder.

### 3. Open the Project Folder

Open the extracted project folder using **Visual Studio Code** or any Python IDE.

### 4. Install Required Libraries

Install the required packages individually:

```bash
pip install requests
pip install beautifulsoup4
pip install pandas
pip install matplotlib
```

Or install all dependencies at once:

```bash
pip install -r requirements.txt
```

---

## Required Libraries

- **requests** – Used for sending HTTP requests to scholarship websites.
- **beautifulsoup4 (bs4)** – Used for extracting scholarship information from HTML pages.
- **pandas** – Used for reading, writing, and managing scholarship data in CSV files.
- **matplotlib** – Used for displaying scholarship statistics in graphical form.
- **tkinter** – Included with most Python installations.

---

## How to Run the Project

Run the following command:

```bash
python main.py
```

or

```bash
python3 main.py
```

After running the project:

1. Click **Scrape Data** to collect scholarships.
2. Click **Show All** to display all records.
3. Use **Filter Country** to search scholarships by country.
4. Click **Load Deadlines**.
5. Click **Load Eligibility**.
6. Click **Statistics** to view graphical analysis.

---

## Features

- Scrape scholarship opportunities automatically.
- Extract scholarship titles.
- Detect scholarship country.
- Load scholarship deadlines.
- Load eligibility criteria.
- Store data in CSV format.
- Filter scholarships by country.
- Display statistics using charts.
- Open scholarship webpages directly from the application.

---

## Project Structure

```text
ScholarScout/
│
├── main.py
├── scraper.py
├── parser.py
├── saver.py
├── config.py
├── load_deadline.py
├── load_eligibility.py
├── scholarships.csv
│
├── scrapers/
│   ├── crawler.py
│   └── opportunities.py
│
└── README.md
```

---

## Expected Output

After running the application successfully, the ScholarScout GUI will appear.

Users can:

- View scholarship records
- Filter scholarships by country
- Load scholarship deadlines
- Load eligibility information
- View graphical statistics
- Open scholarship links in a web browser

### GUI Layout

```text
+----------------------------------------------------------------------------------+
|               ScholarScout – Scholarship Finder System                           |
+----------------------------------------------------------------------------------+

+----------------------+  +------------------------------------------------------+
| MENU                 |  | Scholarship Results                                  |
+----------------------+  +----+-----------+---------+----------+-----------+----+
| Scrape Data          |  | ID | Title     | Country | Deadline | Eligibility|Link|
| Show All             |  +----+-----------+---------+----------+-----------+----+
| Filter Country       |  |    |           |         |          |           |    |
| Load Deadlines       |  |    |           |         |          |           |    | ← Scroll Bar
| Load Eligibility     |  |    |           |         |          |           |    |
| Statistics           |  |    |           |         |          |           |    |
| Exit                 |  |    |           |         |          |           |    |
+----------------------+  +----+-----------+---------+----------+-----------+----+

                              ↑
                       Vertical Scroll Bar
```