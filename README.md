# MPOnline & Library Management System

This repository contains assignments and projects for MPOnline, including a full-stack **Library Management System** built with ASP.NET Core MVC.

## Library Management System (`LMSystem`)

A sleek, premium ASP.NET Core MVC application for managing a library's books, borrow records, students, and librarians.

### Features
- **Dashboard**: Overview of total students, books, librarians, and borrowing records.
- **Mock Fallback**: The app intelligently defaults to mock data if a local SQL server database isn't running, allowing for instant visual previews without setup.
- **Premium UI**: Dark green and gold aesthetic using modern fonts (Inter & Playfair Display).

### Prerequisites
- [.NET 8.0 SDK](https://dotnet.microsoft.com/en-us/download/dotnet/8.0) installed on your machine.

### How to Run Locally

1. Clone this repository to your local machine:
   ```bash
   git clone https://github.com/BhagyaMorabia/mponline.git
   ```

2. Navigate into the library management system directory:
   ```bash
   cd mponline/LMSystem
   ```

3. Start the application using the .NET CLI:
   ```bash
   dotnet run
   ```
   *(Alternatively, use `dotnet watch run` to automatically reload the app when making code changes).*

4. Open your browser and navigate to the URL shown in the terminal (typically `http://localhost:5000`).

### Database Note
The application is configured to connect to `(localdb)\MSSQLLocalDB` using raw ADO.NET. If the database `LMS` does not exist, the application will catch the connection error and serve built-in mock data instead. This ensures anyone cloning the repository can seamlessly test and view the UI immediately.
