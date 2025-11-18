# Rumi Press - Book Distribution Expense Tracker
*Developed by K11 Software Solutions*

A Django-based web application for tracking book distribution expenses with comprehensive analytics and reporting.

## Features

- 📚 Book-specific expense tracking (title, authors, publisher, category)
- 📊 Interactive charts and analytics
- 👤 User authentication and profiles  
- 🎨 Modern responsive UI with glass-morphism effects
- 📱 Mobile-friendly design
- 🔍 Advanced filtering and search
- 📈 Ed-tech category management
- 💾 Excel import/export functionality

## Tech Stack

- **Backend**: Django 5.2.8, Python 3.13+
- **Database**: SQLite (development), PostgreSQL ready
- **Frontend**: Bootstrap CSS, Chart.js, Custom CSS
- **Images**: Pillow for image processing
- **Data**: pandas, openpyxl for Excel handling

## Quick Start

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd A-Django-based-Personal-Expenses-Tracking-App-master
   ```

2. **Set up virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # source .venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install django pillow pandas openpyxl
   ```

4. **Configure environment**
   - Copy `ExpenseTracker/settings.py` and update SECRET_KEY
   - Set DEBUG = False for production

5. **Database setup**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. **Run the application**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Main app: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Project Structure

```
├── ExpenseTracker/          # Django project settings
├── home/                    # Main application
│   ├── models.py           # Database models
│   ├── views.py            # Business logic
│   ├── urls.py             # URL routing
│   └── management/         # Custom commands
├── templates/              # HTML templates
├── static/                # CSS, JS, images
└── manage.py              # Django management
```

## Key URLs

- `/` - Dashboard
- `/add-distribution/` - Add new expense
- `/book-distribution-tables/` - Data tables
- `/charts/` - Analytics dashboard
- `/profile/` - User profile

## Security Notes

- Never commit `db.sqlite3` or Excel files with real data
- Update SECRET_KEY for production
- Use environment variables for sensitive settings
- Enable HTTPS in production

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational/business use. Please respect data privacy.

## Support

For issues or questions, please create a GitHub issue or contact the development team.