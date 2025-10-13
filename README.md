# 🌐 Django N-Tier Architecture Project  

This project demonstrates how to build a Django application using the **N-Tier Architecture** approach.  
It focuses on **inserting data** into database tables and **retrieving related data** across tables using Django ORM.  

---

## 🏛 What is N-Tier Architecture?  

In software design, **N-Tier Architecture** divides an application into separate layers:  

1. **Presentation Layer (Templates)** → Handles user interface (HTML pages and forms).  
2. **Business Logic Layer (Views)** → Contains the logic for processing data and linking models with templates.  
3. **Data Layer (Models)** → Defines the structure of the database and manages data storage and retrieval.  

Django naturally follows this architecture through its **Models, Views, and Templates (MVT)** framework.  

---

## 📖 About the Project  

- The project defines three database tables: **Topic**, **Webpage**, and **AccessRecord**.  
- These tables are linked using **Foreign Keys**, which represent real-world relationships:  
  - A **Topic** can have multiple **Webpages**.  
  - A **Webpage** can have multiple **AccessRecords**.  

The application demonstrates how to:  
1. **Insert new data** into each table.  
2. **Retrieve related data** from one table to another using Django ORM.  

---

##  Workflow  

### 1. Insert Operations  
- Users can add new Topics, Webpages, and AccessRecords using forms.  
- Data is stored in the database using Django ORM (`get_or_create`) to prevent duplication.  

### 2. Retrieve Operations  
- Data can be displayed from each table.  
- Related data can also be fetched:  
  - Example: Get all Webpages under the **"Cricket"** Topic.  
  - Example: Get all AccessRecords of the **"ESPN"** Webpage.  

### 3. Queryset Operations  
The project demonstrates Django ORM queries such as:  
- Ordering records by name or length.  
- Excluding specific records.  
- Displaying limited records.  

---

##  Django ORM Field Lookups (Filters)  

This project also demonstrates **field lookups in Django ORM**, which allow filtering data with specific conditions.  

### Webpage Queries  
- **Exact Match** → Retrieve data where a field matches a specific value.  
- **In Lookup** → Retrieve data where a field matches any value from a given list.  
- **Range Lookup** → Retrieve data where a field value falls within a certain range.  
- **Comparison Lookups** → Greater than, less than, greater/less than or equal to.  
- **Null Check** → Find records where a field is null or not null.  
- **String Lookups** → Filter records by:  
  - Starting with certain letters  
  - Ending with certain letters  
  - Containing specific substrings  
  - Matching a regular expression pattern  
- **Combining Conditions** → Use **AND** (all conditions must be true) or **OR** (at least one condition true).  

### AccessRecord Queries  
- Filter by **year**, **month**, or **day** from a date field.  

👉 These lookups make querying efficient without writing raw SQL.  

---

##  Example Relationship  

- **Topic** → `Sports`  
  - **Webpage** → `ESPN`, `Cricbuzz`  
    - **AccessRecord** → Author = "John", Date = "2025-10-10"  

This means:  
- The Topic **"Sports"** has a Webpage **"ESPN"**.  
- The Webpage **"ESPN"** has an AccessRecord created by **"John"** on **2025-10-10**.  

---

##  Key Learning Points  

- Designing Django models with **relationships** (ForeignKey).  
- Inserting and retrieving data across multiple tables.  
- Using Django ORM **queryset operations** and **field lookups**.  
- Filtering data with string, numeric, null, and date lookups.  
- Combining queries using **AND/OR conditions**.  
- Implementing the **N-Tier Architecture** (Models, Views, Templates).  

---

##  Features  

- Follows **N-Tier Architecture**.  
- Demonstrates **Django ORM relationships and field lookups**.  
- Covers **Create and Read (CRUD)** operations.  
- Shows how to work with **related data across tables**.  
- Beginner-friendly example to understand Django ORM and MVT.  
